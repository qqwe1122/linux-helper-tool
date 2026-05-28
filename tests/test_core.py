import unittest
from linux_helper.core import system_info, disk_usage, read_speed

class TestCore(unittest.TestCase):
    def test_system_info(self):
        self.assertIn('Hostname', system_info())

    def test_disk_usage(self):
        self.assertGreaterEqual(disk_usage('/')['Total GB'], 0)

    def test_read_speed(self):
        self.assertGreater(read_speed(1), 0)

if __name__ == '__main__':
    unittest.main()
