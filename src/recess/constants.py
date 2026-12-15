"""Values that must match the official client: versions, client ids, addresses. When it updates,
only this file should need changes. Baseline: client 26.11.949.1.
"""

OAUTH_CLIENT_ID = "288248051412-vv0s657lfvhvt7iq579qlsftue7dul35.apps.googleusercontent.com"
OAUTH_CLIENT_SECRET = "4R_XNOPmOjFVTRVpg-nMD93W"
OAUTH_AUTH_URL = "https://accounts.google.com/o/oauth2/auth"
OAUTH_TOKEN_URL = "https://oauth2.googleapis.com/token"
OAUTH_SUCCESS_URL = "https://play.google.com/auth/signin/success"
OAUTH_TOKEN_SCOPES = (
    "email",
    "https://www.googleapis.com/auth/games_lite",
    "https://www.googleapis.com/auth/experimentsandconfigs",
    "https://www.googleapis.com/auth/googleplay",
    "https://www.googleapis.com/auth/games.firstparty",
    "https://www.googleapis.com/auth/supportcontent",
    "https://www.googleapis.com/auth/client_channel",
    "https://www.googleapis.com/auth/cases",
)
OAUTH_BROWSER_EXTRA_SCOPE = "https://www.googleapis.com/auth/flexible-api"

TOKEN_BOOTSTRAP_URL = "https://oauthtokenbootstrap.googleapis.com/v1/tokenbootstrap"
ANDROID_CLIENT_ID = "1070009224336-sdh77n7uot3oc99ais00jmuft6sk2fg9.apps.googleusercontent.com"

CLIENT_VERSION = "26.11.949.1"
GDS_VERSION = "26.11.578.0"
CEF_VERSION_STRING = "117.1.0+ga287baf+chromium-117.0.5938.62+piper-567611259"

STORE_USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36"
)
STORE_CLIENT_HINT_BRANDS = (
    ("Not;A=Brand", "8.0.0.0"),
    ("Chromium", "117.0.5938.62"),
)
STORE_CHROME_FULL_VERSION = "117.0.5938.62"
# For navigator.userAgentData: Windows 10.
STORE_PLATFORM_VERSION = "10.0.0"

STORE_URL = "https://play.google.com/googleplaygamesfe/"

# Requests to these domains and all their subdomains get the store headers...
TOKEN_HOST_DOMAINS = ("google.com", "youtube.com")
# ...except this one: they would break its CORS preflight.
TOKEN_HOST_EXCLUDED = ("signaler-pa.clients6.google.com",)

# The update check for the official client's full package, which holds Google's Android files.
UPDATE_URL = "https://update.googleapis.com/service/update2/json"
UPDATE_PROTOCOL = "3.1"
UPDATE_UPDATER_VERSION = "1.3.36.372"
UPDATE_OS_VERSION = "10.0.19045.0"
CLIENT_UPDATE_APP_ID = "{47B07D71-505D-4665-AFD4-4972A30C6530}"
CLIENT_UPDATE_BRAND = "GGLS"
CLIENT_UPDATE_AP_FULL = "beta,ecs=2,"

# PCS's ports: the host writes to the first and reads from the second.
PCS_RECV_PORT = 50050
PCS_SEND_PORT = 50051

# Boot progress, in percent, once Android's system services are up, and once PCS's are.
BOOT_PROGRESS_SYSTEM_SERVICES = 90
BOOT_PROGRESS_PCS_SERVICES = 94
