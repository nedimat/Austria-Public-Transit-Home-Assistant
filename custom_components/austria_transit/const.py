DOMAIN = "austria_transit"

# ÖBB native HAFAS mgate endpoint (used by ÖBB's own web journey planner).
# AID is a public client identifier; ÖBB may rotate or rate-limit it.
API_BASE_DEFAULT = "https://fahrplan.oebb.at/bin/mgate.exe"
OEBB_AID = "OWDL4fE4ixNiPBBm"
API_BASE = API_BASE_DEFAULT  # kept for any direct imports

CONF_STOP_ID = "stop_id"
CONF_STOP_NAME = "stop_name"
CONF_DIRECTION_FILTER = "direction_filter"
CONF_LINE_FILTER = "line_filter"
CONF_PRODUCTS = "products"
CONF_VIA_STOP = "via_stop"          # user-facing search text
CONF_VIA_STOP_ID = "via_stop_id"    # resolved stop ID used for matching
CONF_VIA_STOP_NAME = "via_stop_name"  # resolved display name
CONF_MAX_DEPARTURES = "max_departures"
CONF_DURATION = "duration"
CONF_SCAN_INTERVAL = "scan_interval"
CONF_API_BASE = "api_base"

DEFAULT_MAX_DEPARTURES = 5
DEFAULT_SCAN_INTERVAL = 300  # seconds
DEFAULT_DURATION = 360  # minutes to look ahead

# Exact product values returned by oebb.transport.rest line.product field
PRODUCT_NAMES = {
    "nationalExpress": "RailJet/ICE",
    "national": "Intercity/EC",
    "interregional": "Interregional",
    "regional": "Regional",
    "suburban": "S-Bahn",
    "bus": "Bus",
    "ferry": "Ferry",
    "subway": "U-Bahn",
    "tram": "Tram",
    "onCall": "Rufbus",
}

# ÖBB HAFAS StationBoard PROD bitmasks (verified against fahrplan.oebb.at)
PRODUCT_TO_PCLS: dict[str, int] = {
    "nationalExpress": 1 | 2,
    "national": 4 | 4096,
    "interregional": 8,
    "regional": 16,
    "suburban": 32,
    "subway": 256,
    "tram": 512,
    "bus": 64,
    "ferry": 128,
    "onCall": 1024,
}
