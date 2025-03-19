import os
from cryptography import x509
from cryptography.x509.oid import NameOID
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from datetime import datetime, timedelta

def create_ca():
    """
    Creates a Certificate Authority (CA) by generating a private key
    and a self-signed certificate. Returns the key and certificate.
    """
    # Generate CA's private key
    ca_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048
    )
    
    # Create self-signed certificate for CA
    ca_subject = x509.Name([
        x509.NameAttribute(NameOID.COUNTRY_NAME, "US"),
        x509.NameAttribute(NameOID.STATE_OR_PROVINCE_NAME, "CA"),
        x509.NameAttribute(NameOID.LOCALITY_NAME, "San Francisco"),
        x509.NameAttribute(NameOID.ORGANIZATION_NAME, "Workshop CA"),
        x509.NameAttribute(NameOID.COMMON_NAME, "Workshop CA Root")
    ])
    
    ca_cert = x509.CertificateBuilder().subject_name(
        ca_subject
    ).issuer_name(
        ca_subject  # Self-signed, so issuer = subject
    ).public_key(
        ca_key.public_key()
    ).serial_number(
        x509.random_serial_number()
    ).not_valid_before(
        datetime.utcnow()
    ).not_valid_after(
        datetime.utcnow() + timedelta(days=3650)  # 10 years
    ).add_extension(
        x509.BasicConstraints(ca=True, path_length=None), critical=True
    ).add_extension(
        x509.KeyUsage(
            digital_signature=True,
            content_commitment=False,
            key_encipherment=False,
            data_encipherment=False,
            key_agreement=False,
            key_cert_sign=True,
            crl_sign=True,
            encipher_only=False,
            decipher_only=False
        ), critical=True
    ).sign(ca_key, hashes.SHA256())
    
    # Ensure the certs directory exists
    os.makedirs('certs', exist_ok=True)
    
    # Save CA private key
    with open('certs/ca.key', 'wb') as f:
        f.write(ca_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        ))
    
    # Save CA certificate
    with open('certs/ca.crt', 'wb') as f:
        f.write(ca_cert.public_bytes(serialization.Encoding.PEM))
    
    print("CA certificate created successfully")
    return ca_key, ca_cert

def create_certificate(common_name, ca_key, ca_cert, is_server=False):
    """
    Creates a certificate signed by the CA.
    Returns the key and certificate.
    """
    # Generate private key
    key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048
    )
    
    # Create CSR
    subject = x509.Name([
        x509.NameAttribute(NameOID.COUNTRY_NAME, "US"),
        x509.NameAttribute(NameOID.STATE_OR_PROVINCE_NAME, "CA"),
        x509.NameAttribute(NameOID.LOCALITY_NAME, "San Francisco"),
        x509.NameAttribute(NameOID.ORGANIZATION_NAME, "Workshop Demo"),
        x509.NameAttribute(NameOID.COMMON_NAME, common_name)
    ])
    
    # Extensions for server or client certificate
    extensions = []
    
    # Basic constraints
    extensions.append(
        x509.BasicConstraints(ca=False, path_length=None)
    )
    
    # Key usage
    extensions.append(
        x509.KeyUsage(
            digital_signature=True,
            content_commitment=False,
            key_encipherment=True,
            data_encipherment=False,
            key_agreement=False,
            key_cert_sign=False,
            crl_sign=False,
            encipher_only=False,
            decipher_only=False
        )
    )
    
    # Extended key usage based on certificate type
    if is_server:
        extensions.append(
            x509.ExtendedKeyUsage([
                x509.oid.ExtendedKeyUsageOID.SERVER_AUTH
            ])
        )
        # Add subject alternative name for server
        extensions.append(
            x509.SubjectAlternativeName([
                x509.DNSName(common_name),
                x509.DNSName('localhost'),
                x509.IPAddress(ipaddress.IPv4Address('127.0.0.1'))
            ])
        )
    else:
        extensions.append(
            x509.ExtendedKeyUsage([
                x509.oid.ExtendedKeyUsageOID.CLIENT_AUTH
            ])
        )
    
    # Create certificate
    builder = x509.CertificateBuilder().subject_name(
        subject
    ).issuer_name(
        ca_cert.subject
    ).public_key(
        key.public_key()
    ).serial_number(
        x509.random_serial_number()
    ).not_valid_before(
        datetime.utcnow()
    ).not_valid_after(
        datetime.utcnow() + timedelta(days=365)  # 1 year
    )
    
    # Add all extensions
    for extension in extensions:
        try:
            builder = builder.add_extension(extension, critical=False)
        except ValueError as e:
            # Skip if there's an issue with an extension (e.g., missing ipaddress module)
            print(f"Warning: Skipping extension due to error: {e}")
    
    # Sign the certificate with CA key
    cert = builder.sign(ca_key, hashes.SHA256())
    
    # Save private key
    key_path = f'certs/{common_name}.key'
    with open(key_path, 'wb') as f:
        f.write(key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption()
        ))
    
    # Save certificate
    cert_path = f'certs/{common_name}.crt'
    with open(cert_path, 'wb') as f:
        f.write(cert.public_bytes(serialization.Encoding.PEM))
    
    print(f"{common_name} certificate created successfully")
    return key, cert, key_path, cert_path

if __name__ == "__main__":
    import ipaddress
    
    # Create CA
    ca_key, ca_cert = create_ca()
    
    # Create server certificate
    server_key, server_cert, server_key_path, server_cert_path = create_certificate(
        "server.workshop.local", ca_key, ca_cert, is_server=True
    )
    
    # Create client certificate
    client_key, client_cert, client_key_path, client_cert_path = create_certificate(
        "client.workshop.local", ca_key, ca_cert, is_server=False
    )
    
    print("\nCertificates generated successfully:")
    print(f"CA Certificate: certs/ca.crt")
    print(f"Server Certificate: {server_cert_path}")
    print(f"Server Key: {server_key_path}")
    print(f"Client Certificate: {client_cert_path}")
    print(f"Client Key: {client_key_path}")
