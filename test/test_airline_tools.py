import unittest
from agent_config.tools import airline

class TestAirlineTools(unittest.TestCase):
    def test_check_flight_status_not_found(self):
        result = airline.check_flight_status("NONEXISTENT")
        self.assertIn("error", result)

    def test_lookup_booking_not_found(self):
        result = airline.lookup_booking("NONEXISTENT")
        self.assertIn("error", result)

    def test_process_refund_not_found(self):
        result = airline.process_refund("NONEXISTENT", "CUST001")
        self.assertIn("error", result)

    def test_process_rebooking_not_found(self):
        result = airline.process_rebooking("NONEXISTENT", "CUST001", "FL123")
        self.assertIn("error", result)

    def test_process_claim(self):
        result = airline.process_claim("CLAIM001", "CUST001", "BOOK001", "compensation")
        self.assertEqual(result["status"], "submitted")

if __name__ == "__main__":
    unittest.main()
