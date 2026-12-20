import hashlib
import base64
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import rsa, padding


def sha256_hash(message):
    return hashlib.sha256(message.encode('utf-8')).hexdigest()


class DigitalSignature:
    def __init__(self):
        self.private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        self.public_key = self.private_key.public_key()

    @staticmethod
    def signature_padding():
        return padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH)

    def sign(self, message):
        return self.private_key.sign(message.encode('utf-8'), self.signature_padding(), hashes.SHA256())

    def verify(self, message, signature):
        try:
            self.public_key.verify(signature, message.encode('utf-8'), self.signature_padding(), hashes.SHA256())
            return True
        except InvalidSignature:
            return False


class VehicleRegistry:
    def __init__(self):
        self.vehicles = {}

    @staticmethod
    def normalize(plate):
        return ''.join(plate.upper().split()).replace('-', '')

    def register(self, plate, owner, model):
        plate = self.normalize(plate)
        if not plate or not plate.isalnum() or not owner.strip() or not model.strip():
            raise ValueError('Enter a valid number plate, owner and model.')
        if plate in self.vehicles:
            raise ValueError('Number plate already registered.')
        self.vehicles[plate] = {'number_plate': plate, 'owner': owner.strip(), 'model': model.strip()}

    def get(self, plate):
        return self.vehicles.get(self.normalize(plate))


def main():
    registry = VehicleRegistry()
    signer = DigitalSignature()
    print('RSA public-private key pair generated for this session.')
    while True:
        print('\n=== CRYPTOGRAPHY AND BLOCKCHAIN FUNDAMENTALS ===')
        print('1. Generate SHA-256 Hash\n2. Create Digital Signature\n3. Verify Digital Signature\n4. Register Vehicle\n5. Retrieve Vehicle\n6. Exit')
        try:
            choice = input('Enter your choice: ').strip()
            if choice == '1':
                print('SHA-256:', sha256_hash(input('Enter message: ')))
            elif choice == '2':
                signature = signer.sign(input('Enter message: '))
                print('Digital signature (Base64):', base64.b64encode(signature).decode('ascii'))
            elif choice == '3':
                message = input('Enter original message: ')
                encoded = input('Enter Base64 signature: ').strip()
                try:
                    signature = base64.b64decode(encoded, validate=True)
                    print('Signature is valid.' if signer.verify(message, signature) else 'Signature is invalid.')
                except ValueError:
                    print('Invalid Base64 signature.')
            elif choice == '4':
                registry.register(input('Number plate: '), input('Owner name: '), input('Model: '))
                print('Vehicle registered successfully.')
            elif choice == '5':
                vehicle = registry.get(input('Number plate: '))
                if vehicle is None:
                    print('Vehicle not found.')
                else:
                    print('Number plate:', vehicle['number_plate'])
                    print('Owner:', vehicle['owner'])
                    print('Model:', vehicle['model'])
            elif choice == '6':
                print('Goodbye!')
                break
            else:
                print('Invalid choice. Select 1 to 6.')
        except ValueError as error:
            print('Error:', error)
        except (EOFError, KeyboardInterrupt):
            print('\nGoodbye!')
            break


if __name__ == '__main__':
    main()
