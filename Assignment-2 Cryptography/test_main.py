import unittest
from main import sha256_hash, DigitalSignature, VehicleRegistry


class TestProject(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.signer = DigitalSignature()

    def test_hash(self):
        self.assertEqual(sha256_hash('abc'), 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad')

    def test_valid_signature(self):
        self.assertTrue(self.signer.verify('hello', self.signer.sign('hello')))

    def test_changed_message(self):
        self.assertFalse(self.signer.verify('changed', self.signer.sign('hello')))

    def test_wrong_key(self):
        self.assertFalse(DigitalSignature().verify('hello', self.signer.sign('hello')))

    def test_register_and_get(self):
        registry = VehicleRegistry()
        registry.register('GJ01 AB1234', 'Raj', 'Swift')
        self.assertEqual(registry.get('gj01ab1234')['owner'], 'Raj')

    def test_duplicate(self):
        registry = VehicleRegistry()
        registry.register('GJ01AB1234', 'Raj', 'Swift')
        with self.assertRaises(ValueError):
            registry.register('gj01-ab1234', 'Jay', 'City')

    def test_missing_vehicle(self):
        self.assertIsNone(VehicleRegistry().get('GJ01AB1234'))

    def test_empty_fields(self):
        with self.assertRaises(ValueError):
            VehicleRegistry().register('', 'Raj', 'Swift')


if __name__ == '__main__':
    unittest.main()
