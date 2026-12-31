# rtsp-url-builder

Build, parse and redact **Hikvision / Dahua RTSP URLs** — main/sub streams,
any channel — in dependency-free Python (stdlib only).

```bash
pip install rtsp-url-builder
rtsp-url build hikvision 192.0.2.10 --channel 3 --stream sub
# rtsp://admin:PASSWORD@192.0.2.10:554/Streaming/Channels/302

rtsp-url build dahua 192.0.2.10 --channel 2 --stream main
# rtsp://admin:PASSWORD@192.0.2.10:554/cam/realmonitor?channel=2&subtype=0

rtsp-url parse 'rtsp://admin:x@192.0.2.10:554/Streaming/Channels/402'
rtsp-url redact 'rtsp://admin:secret@192.0.2.10:554/Streaming/Channels/101'
```

Library use:

```python
from rtsp_url_builder import build_rtsp_url, parse_rtsp_url, redact_rtsp_url
url = build_rtsp_url("hikvision", "192.0.2.10", channel=1, stream="main")
```

## Safety
Use a **view-only recorder account**, keep RTSP on LAN/VPN (never port-forward
recorders), and never commit real passwords — the default is a placeholder.

## Contributing
Model/firmware reports welcome (no IPs, passwords or customer data).
Run tests: `python3 -m unittest discover -s tests -v`

MIT licensed.
