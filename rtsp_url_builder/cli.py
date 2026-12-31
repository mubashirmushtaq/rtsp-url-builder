import argparse, json, sys
from .core import build_rtsp_url, parse_rtsp_url, redact_rtsp_url

def main(argv=None):
    ap = argparse.ArgumentParser(prog="rtsp-url", description="Hikvision/Dahua RTSP URL builder")
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build"); b.add_argument("brand"); b.add_argument("host")
    b.add_argument("--channel", type=int, default=1); b.add_argument("--stream", default="main")
    b.add_argument("--username", default="admin"); b.add_argument("--password", default="PASSWORD")
    b.add_argument("--port", type=int, default=554)
    p = sub.add_parser("parse"); p.add_argument("url")
    r = sub.add_parser("redact"); r.add_argument("url")
    a = ap.parse_args(argv)
    try:
        if a.cmd == "build":
            print(build_rtsp_url(a.brand, a.host, a.channel, a.stream, a.username, a.password, a.port))
        elif a.cmd == "parse":
            print(json.dumps(parse_rtsp_url(a.url), indent=2))
        else:
            print(redact_rtsp_url(a.url))
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr); return 2
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
