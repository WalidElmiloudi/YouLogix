import unittest
from app.core.security import hash_password , verify_password , create_access_token , decode_access_token


class TestSecurity(unittest.TestCase):
    def test_verify_password(self):
        self.assertEqual(verify_password("password123",hash_password("password123")),True) # add assertion here

    def test_jwt_token(self):
        token = create_access_token({"sub":"1"})

        self.assertEqual(decode_access_token(token)["sub"],"1")
        self.assertIsNone(decode_access_token("invalid-token"))


if __name__ == '__main__':
    unittest.main()
