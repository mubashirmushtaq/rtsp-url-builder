"""RTSP URL builder/parser for Hikvision and Dahua recorders. Stdlib only."""
from .core import build_rtsp_url, parse_rtsp_url, redact_rtsp_url

__all__ = ["build_rtsp_url", "parse_rtsp_url", "redact_rtsp_url"]
__version__ = "0.1.0"
