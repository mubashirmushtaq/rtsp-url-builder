"""Build, parse and redact Hikvision/Dahua RTSP URLs.

Safety: use a view-only recorder account, keep RTSP on LAN/VPN, and never
commit real passwords. The default password placeholder is "PASSWORD".
"""
from urllib.parse import quote, unquote, urlparse, parse_qs


def build_rtsp_url(brand, host, channel=1, stream="main",
                   username="admin", password="PASSWORD", port=554):
    brand = brand.lower()
    if channel < 1:
        raise ValueError("channel must be >= 1")
    if stream not in ("main", "sub"):
        raise ValueError("stream must be main or sub")
    if not (1 <= port <= 65535):
        raise ValueError("port must be 1-65535")
    user, pw = quote(username, safe=""), quote(password, safe="")
    if brand == "hikvision":
        code = channel * 100 + (1 if stream == "main" else 2)
        path = f"/Streaming/Channels/{code}"
    elif brand == "dahua":
        subtype = 0 if stream == "main" else 1
        path = f"/cam/realmonitor?channel={channel}&subtype={subtype}"
    else:
        raise ValueError("brand must be hikvision or dahua")
    return f"rtsp://{user}:{pw}@{host}:{port}{path}"


def parse_rtsp_url(url):
    """Parse an RTSP URL into parts, detecting brand/channel/stream if known."""
    p = urlparse(url)
    if p.scheme not in ("rtsp", "rtsps"):
        raise ValueError("not an rtsp:// URL")
    info = {
        "host": p.hostname, "port": p.port or 554,
        "username": unquote(p.username) if p.username else None,
        "path": p.path, "brand": "unknown", "channel": None, "stream": None,
    }
    if p.path.startswith("/Streaming/Channels/"):
        code = p.path.rsplit("/", 1)[-1]
        if code.isdigit():
            info.update(brand="hikvision", channel=int(code) // 100,
                        stream="main" if code.endswith("1") else "sub")
    elif p.path.startswith("/cam/realmonitor"):
        q = parse_qs(p.query)
        info.update(brand="dahua",
                    channel=int(q.get("channel", [0])[0]) or None,
                    stream="main" if q.get("subtype", ["0"])[0] == "0" else "sub")
    return info


def redact_rtsp_url(url):
    """Replace the password in an RTSP URL with *** for safe sharing/logging."""
    p = urlparse(url)
    if not p.password:
        return url
    netloc = f"{p.username}:***@{p.hostname}"
    if p.port:
        netloc += f":{p.port}"
    return p._replace(netloc=netloc).geturl()
