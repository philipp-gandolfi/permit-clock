"""2025 Los Angeles fires: four permitting jurisdictions and the dashboards that report them.

The profile names the jurisdictions, the publishers and the vocabulary used in
data/la-rebuild/ so that a figure from one dashboard can be read next to another.
It holds no record-level data and infers no joins.
"""

JURISDICTIONS = {
    "la-county-unincorporated": "Unincorporated Los Angeles County, including Altadena",
    "los-angeles": "City of Los Angeles, including Pacific Palisades",
    "malibu": "City of Malibu",
    "pasadena": "City of Pasadena",
    "four-jurisdictions": "One figure across the four jurisdictions",
}

PUBLISHERS = {
    "ca-state": (
        "State of California, Rebuilding LA dashboard",
        "https://www.ca.gov/lafires/rebuilding-la/",
    ),
    "ca-governor": ("Office of the Governor of California", "https://www.gov.ca.gov/"),
    "la-county-public-works": (
        "LA County Public Works, Permitting Progress Dashboard",
        "https://recovery.lacounty.gov/rebuilding/permitting-progress-dashboard/",
    ),
    "city-of-los-angeles": (
        "City of Los Angeles, rebuilding progress on LA Strong: Return & Rebuild",
        "https://recovery.lacity.gov/",
    ),
    "city-of-malibu": (
        "City of Malibu, Rebuild Dashboard",
        "https://maliburebuilds.org/rebuild-dashboard/",
    ),
    "city-of-pasadena": (
        "City of Pasadena, Rebuild Permit Status",
        "https://experience.arcgis.com/experience/d4c4617a88204a869a37404d1496cfbd",
    ),
}

AREAS = {
    "all": "Every area the publisher reports",
    "eaton": "Eaton fire area",
    "palisades": "Palisades fire area",
}

# measure: (kind, clock_part). A duration's clock part says which stretch it times.
MEASURES = {
    "applications_received": ("count", ""),
    "in_planning_review": ("count", ""),
    "planning_approved": ("count", ""),
    "in_review": ("count", ""),
    "plans_approved": ("count", ""),
    "permits_issued": ("count", ""),
    "under_construction": ("count", ""),
    "completed": ("count", ""),
    "days_to_permit": ("duration", "total"),
    "days_in_review": ("duration", "agency_review"),
    "days_with_applicant": ("duration", "with_applicant"),
}

EVENTS = {
    "application_received": "A permit application is received",
    "recovery_application_received": "The County Recovery Application is received",
    "permit_issued": "The building permit is issued",
}

SCOPES = {
    "all_permit_types": "Every permit type, including repairs",
    "all_permits_in_burn_area": "Every permit issued within the burn area, of every trade",
    "sfr_duplex_adu": "Single-family homes, duplexes and ADUs",
    "new_residential": "New residential construction",
    "sfr": "Single-family residences, possibly several structures on one property",
    "homes": "Rebuilding homes, as the source words it",
}

UNITS = {
    "application": "One permit application; one address can have several",
    "parcel": "One parcel",
    "permit": "One permit; one address can have several",
    "address": "One unique address",
    "property": "One property, possibly with several structures",
    "project": "One project",
    "certificate": "One certificate of occupancy",
}
