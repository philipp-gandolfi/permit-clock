"""Verified DataSF field mappings. No joins are inferred between systems."""

import hashlib
import re
from collections.abc import Mapping

from ..contract import FIELDS

BASE = "https://data.sf.gov"
DATASETS = {
    "gzxm-jz5j": {
        "title": "Building Permit Application Issuance Metrics",
        "fields": "bpa_addenda,permit_type,otc_ih,filed_date,issued_date,business_days,data_as_of",
        "where": "issued_date >= '{since}' AND issued_date < '{until}'",
        "order": "bpa_addenda",
    },
    "abh5-gwaq": {
        "title": "Building Permit Completeness Check Review Metrics",
        "fields": (
            "submission_id,review_result,start_date,end_date,end_date_source,sla_days,data_as_of"
        ),
        "where": "start_date >= '{since}' AND start_date < '{until}'",
        "order": "submission_id,start_date,end_date",
    },
    "d4jk-jw33": {
        "title": "Planning Department Project Application Review Metrics",
        "fields": (
            "b1_alt_id,project_stage,observation_window_type,observation_window_date,"
            "start_event_type,start_event_date,end_event_type,end_event_date,"
            "potential_error,data_as_of"
        ),
        "where": "observation_window_date >= '{since}' AND observation_window_date < '{until}'",
        "order": "b1_alt_id,project_stage,start_event_date,end_event_date",
    },
    "tyz3-vt28": {
        "title": "PermitSF Permitting Data",
        "fields": (
            "recordid,application_type,recordtype,status_detail,submitted_date,"
            "permit_issued_date,submit_to_issue_biz,data_as_of"
        ),
        "where": "submitted_date >= '{since}' AND submitted_date < '{until}'",
        "order": "recordid",
    },
    "5bat-azvb": {
        "title": "Building Permit Application Review Metrics",
        "fields": (
            "primary_key,permit_type,department,station,review_type,review_number,"
            "start_date,finish_date,start_date_source,data_as_of"
        ),
        "where": "start_date >= '{since}' AND start_date < '{until}'",
        "order": "primary_key",
    },
}
KNOWN_PORTAL_TYPES = {
    "Doors, siding, windows permit",
    "Reroofing permit",
    "Fire alarm permit",
    "Fire sprinkler permit",
    "Special event intake form",
    "Kitchen or bath remodeling permit",
    "Sign or awning permit",
    "Plumbing and mechanical permit",
    "Electrical permit (standard)",
    "Electrical permit (non-addressed)",
}


def token(value: str) -> str:
    return re.sub(r"[^a-z0-9._-]+", "-", value.lower()).strip("-")[:80] or "unknown"


def record_key(dataset: str, row: Mapping[str, str]) -> str:
    keys = {
        "gzxm-jz5j": ("bpa_addenda",),
        "abh5-gwaq": ("submission_id",),
        "d4jk-jw33": (
            "b1_alt_id",
            "project_stage",
            "start_event_date",
            "end_event_date",
            "start_event_type",
            "end_event_type",
            "observation_window_date",
        ),
        "tyz3-vt28": ("recordid",),
        "5bat-azvb": ("primary_key",),
    }
    identity = "\x1f".join(row.get(k, "") for k in keys[dataset])
    return hashlib.sha256(identity.encode()).hexdigest()[:24] if identity.strip("\x1f") else ""


def normalize(dataset: str, raw: Mapping[str, str]) -> dict[str, str]:
    row = dict.fromkeys(FIELDS, "")
    row.update(
        record_id=record_key(dataset, raw),
        jurisdiction="san-francisco",
        source_id=dataset,
        permit_type="unknown",
        permit_family="unknown",
    )

    def dates(**mapping: str) -> None:
        for target, source in mapping.items():
            value = raw.get(source, "")
            # Preserve malformed values so the checker can report them.
            row[target] = (
                value[:10]
                if re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?", value)
                else value
            )

    if dataset == "tyz3-vt28":
        recordtype = raw.get("recordtype", "")
        row.update(
            observation="permit",
            permit_type=token(recordtype) if recordtype in KNOWN_PORTAL_TYPES else "unknown",
            permit_family=token(raw.get("application_type", "")),
            source_business_days=raw.get("submit_to_issue_biz", ""),
            event_basis="submission-to-issuance",
        )
        if recordtype == "Special event intake form":
            row["observation"] = "preapplication"
        dates(submitted_date="submitted_date", issued_date="permit_issued_date")
    elif dataset == "gzxm-jz5j":
        row.update(
            observation="filing_to_issuance",
            permit_type="type-" + raw.get("permit_type", "unknown"),
            permit_family="building-permit",
            route={"OTC": "otc", "In-House": "in-house"}.get(raw.get("otc_ih", ""), ""),
            event_basis="filed-to-issued",
            payment_required="yes",
            source_business_days=raw.get("business_days", ""),
        )
        dates(event_start_date="filed_date", event_end_date="issued_date")
    elif dataset == "abh5-gwaq":
        row.update(
            observation="completeness_review",
            permit_type="submission",
            permit_family="building-submission",
            event_basis=token(raw.get("end_date_source", "")),
        )
        dates(event_start_date="start_date", event_end_date="end_date")
    elif dataset == "5bat-azvb":
        row.update(
            observation={"First Review": "first_review", "Recheck": "revision_review"}.get(
                raw.get("review_type", ""), "other_review"
            ),
            permit_type="type-" + raw.get("permit_type", "unknown"),
            permit_family=token(raw.get("department", "")),
            event_basis=token(raw.get("start_date_source", "")),
        )
        dates(event_start_date="start_date", event_end_date="finish_date")
    else:
        row.update(
            observation={
                "completeness check": "completeness_review",
                "first plan review": "first_review",
                "resubmission review": "revision_review",
                "accepted to approved": "approval_review",
            }.get(raw.get("project_stage", ""), "other_review"),
            permit_type="planning-project",
            permit_family="planning",
            event_basis=token(
                raw.get("start_event_type", "") + "-to-" + raw.get("end_event_type", "")
            ),
            source_excluded="yes" if raw.get("potential_error", "") else "",
        )
        dates(event_start_date="start_event_date", event_end_date="end_event_date")
    return row
