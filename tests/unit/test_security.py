import unittest
from app.core.security import hash_password , verify_password


class TestSecurity(unittest.TestCase):
    def test_verify_password(self):
        self.assertEqual(verify_password("password123",hash_password("password123")),True) # add assertion here

    def test_jwt_token(self):
        self.assertEqual()


if __name__ == '__main__':
    unittest.main()
