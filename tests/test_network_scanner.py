import unittest
from modules.network_scanner import scan_network

class TestScannerSafety(unittest.TestCase):
    def test_public_network_rejected(self):
        with self.assertRaises(ValueError):
            scan_network("8.8.8.0/24")
    def test_ipv6_rejected(self):
        with self.assertRaises(ValueError):
            scan_network("2001:db8::/64")
    def test_large_network_rejected(self):
        with self.assertRaises(ValueError):
            scan_network("10.0.0.0/8")

if __name__ == "__main__":
    unittest.main()
