import unittest
from rtsp_url_builder import build_rtsp_url, parse_rtsp_url, redact_rtsp_url

class TestBuild(unittest.TestCase):
    def test_hik_main(self):
        self.assertEqual(build_rtsp_url("hikvision", "192.0.2.10", 3, "main"),
                         "rtsp://admin:PASSWORD@192.0.2.10:554/Streaming/Channels/301")
    def test_hik_sub(self):
        self.assertTrue(build_rtsp_url("hikvision", "192.0.2.10", 3, "sub").endswith("/302"))
    def test_dahua_sub(self):
        self.assertIn("channel=2&subtype=1", build_rtsp_url("dahua", "192.0.2.10", 2, "sub"))
    def test_password_encoded(self):
        self.assertIn("p%40ss", build_rtsp_url("dahua", "h", password="p@ss"))
    def test_bad_brand(self):
        with self.assertRaises(ValueError): build_rtsp_url("axis", "h")

class TestParseRedact(unittest.TestCase):
    def test_parse_hik(self):
        i = parse_rtsp_url("rtsp://admin:x@192.0.2.10:554/Streaming/Channels/402")
        self.assertEqual((i["brand"], i["channel"], i["stream"]), ("hikvision", 4, "sub"))
    def test_parse_dahua(self):
        i = parse_rtsp_url("rtsp://admin:x@192.0.2.10/cam/realmonitor?channel=5&subtype=0")
        self.assertEqual((i["brand"], i["channel"], i["stream"]), ("dahua", 5, "main"))
    def test_redact(self):
        self.assertNotIn("secret", redact_rtsp_url("rtsp://admin:secret@192.0.2.10:554/x"))

if __name__ == "__main__":
    unittest.main()
