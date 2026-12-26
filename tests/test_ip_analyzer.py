import unittest
from modules.ip_analyzer import analyze_ip, analyze_network

class TestIPAnalyzer(unittest.TestCase):
    def test_private_ipv4(self):
        self.assertTrue(analyze_ip("192.168.1.10")["is_private"])
    def test_loopback(self):
        self.assertTrue(analyze_ip("127.0.0.1")["is_loopback"])
    def test_ipv6(self):
        self.assertEqual(analyze_ip("2001:4860:4860::8888")["version"], 6)
    def test_invalid_ip(self):
        with self.assertRaises(ValueError):
            analyze_ip("999.999.1.1")
    def test_subnet(self):
        result = analyze_network("192.168.1.10/24")
        self.assertEqual(result["network"], "192.168.1.0/24")
        self.assertEqual(result["usable_hosts"], 254)
    def test_ipv6_no_broadcast(self):
        self.assertEqual(analyze_network("2001:db8::/64")["broadcast_address"],
                         "Not applicable (IPv6)")
    def test_invalid_network(self):
        with self.assertRaises(ValueError):
            analyze_network("bad-network")

if __name__ == "__main__":
    unittest.main()
