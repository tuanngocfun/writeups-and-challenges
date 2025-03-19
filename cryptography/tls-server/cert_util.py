import os
import sys
from cryptography import x509
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import serialization
from cryptography.x509.oid import NameOID

def display_certificate_info(cert_path):
    """Display information about a certificate"""
    try:
        with open(cert_path, 'rb') as cert_file:
            cert_data = cert_file.read()
            cert = x509.load_pem_x509_certificate(cert_data, default_backend())
            
            # Extract subject information
            subject = cert.subject
            issuer = cert.issuer
            
            # Get subject and issuer common names
            subject_cn = None
            issuer_cn = None
            
            for attr in subject:
                if attr.oid == NameOID.COMMON_NAME:
                    subject_cn = attr.value
            
            for attr in issuer:
                if attr.oid == NameOID.COMMON_NAME:
                    issuer_cn = attr.value
            
            # Print certificate information
            print(f"\nCertificate: {cert_path}")
            print(f"Subject: {subject_cn}")
            print(f"Issuer: {issuer_cn}")
            
            # Use UTC-aware datetime properties to avoid deprecation warnings
            try:
                # Try to use the newer UTC properties first
                print(f"Valid From: {cert.not_valid_before_utc}")
                print(f"Valid Until: {cert.not_valid_after_utc}")
            except AttributeError:
                # Fall back to the older properties if needed (for compatibility with older versions)
                print(f"Valid From: {cert.not_valid_before}")
                print(f"Valid Until: {cert.not_valid_after}")
            
            # Check if it's a CA
            basic_constraints = cert.extensions.get_extension_for_oid(x509.ExtensionOID.BASIC_CONSTRAINTS)
            is_ca = basic_constraints.value.ca
            print(f"CA Certificate: {'Yes' if is_ca else 'No'}")
            
            # Key usage if available
            try:
                key_usage = cert.extensions.get_extension_for_oid(x509.ExtensionOID.KEY_USAGE)
                print("Key Usage:")
                if key_usage.value.digital_signature:
                    print("  - Digital Signature")
                if key_usage.value.content_commitment:
                    print("  - Content Commitment")
                if key_usage.value.key_encipherment:
                    print("  - Key Encipherment")
                if key_usage.value.key_cert_sign:
                    print("  - Certificate Signing")
            except x509.ExtensionNotFound:
                print("Key Usage: Not specified")
            
            return True
    
    except FileNotFoundError:
        print(f"Error: Certificate file not found: {cert_path}")
    except Exception as e:
        print(f"Error: {e}")
    
    return False

def list_certificates():
    """List all certificates in the certs directory"""
    if not os.path.exists('certs'):
        print("Certificates directory not found.")
        return
    
    print("\nAvailable certificates:")
    certs = [f for f in os.listdir('certs') if f.endswith('.crt')]
    
    if not certs:
        print("  No certificates found.")
        return
    
    for cert in certs:
        print(f"  - {cert}")

def main():
    """Main function"""
    print("\nCertificate Utility")
    print("==================")
    
    if len(sys.argv) > 1:
        if sys.argv[1] == 'list':
            list_certificates()
        elif sys.argv[1] == 'show' and len(sys.argv) > 2:
            display_certificate_info(sys.argv[2])
        else:
            print("Usage:")
            print("  python cert_util.py list - List all certificates")
            print("  python cert_util.py show <cert_path> - Show certificate details")
    else:
        # Interactive mode
        print("1. List all certificates")
        print("2. Show certificate details")
        choice = input("Select an option (1/2): ")
        
        if choice == "1":
            list_certificates()
        elif choice == "2":
            list_certificates()
            cert_path = input("\nEnter certificate path: ")
            display_certificate_info(cert_path)
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
