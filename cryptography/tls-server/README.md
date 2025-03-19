# Secure Server-Client Communication with TLS

This project implements a secure server-client application using TLS (Transport Layer Security) as specified in the workshop task. The implementation includes creating a Certificate Authority (CA), generating certificates, and establishing secure connections between a server and clients.

## Requirements

- Python 3.6 or later
- Required Python packages:
  - `cryptography`
  - `socket` (standard library)
  - `ssl` (standard library)
  - `threading` (standard library)
  - `json` (standard library)

Install the required packages with:

```bash
pip install cryptography
```

## Files Included

1. `ca_certificate_generator.py` - Creates the Certificate Authority and generates certificates
2. `tls_server.py` - Implements a TLS-enabled server
3. `tls_client.py` - Implements a TLS-enabled client
4. `cert_util.py` - Utility for viewing certificate information

## Getting Started

### 1. Generate Certificates

The certificates are automatically generated when you run the server for the first time, but you can also generate them manually:

```bash
python ca_certificate_generator.py
```

This will create:
- A Certificate Authority (CA) certificate and private key
- A server certificate signed by the CA
- A client certificate signed by the CA

All certificates will be stored in a `certs` directory.

### 2. Start the Server

```bash
python tls_server.py
```

By default, the server requires client certificates. To make client certificates optional:

```bash
python tls_server.py optional
```

### 3. Connect with the Client

```bash
python tls_client.py
```

The client will prompt you to choose whether to use a client certificate for authentication.

## Features

### TLS Server Features

- Secure communication with TLS encryption
- Client certificate verification (can be required or optional)
- Handles both JSON and plain text messages
- Supports multiple concurrent clients
- Basic HTTP response capability
- Detailed connection information logging

### TLS Client Features

- Secure connection to TLS server
- Server certificate verification
- Optional client certificate authentication
- Interactive command-line interface
- Support for both JSON and plain text communication

### Certificate Utility

To view certificate information:

```bash
python cert_util.py
```

## Implementation Details

### RSA and Diffie-Hellman in TLS

This implementation uses TLS, which incorporates both RSA and Diffie-Hellman concepts:

1. **RSA Trapdoor Permutation**: Used for asymmetric cryptography during certificate validation
2. **Diffie-Hellman Key Exchange**: Used during the TLS handshake to establish a shared secret

### TLS Handshake Process

The implementation follows the standard TLS handshake protocol:

1. ClientHello - Client sends supported cipher suites and random data
2. ServerHello - Server selects cipher suite and sends random data
3. Server sends its certificate for authentication
4. Client verifies server certificate
5. Key exchange occurs (PreMasterSecret)
6. Both sides derive the master secret
7. ChangeCipherSpec signals switch to encrypted communication

### Client Authentication (Bonus)

The server can be configured to require client certificates, implementing the bonus requirement for client authentication.

## Security Considerations

- All private keys are stored unencrypted for simplicity. In a production environment, these should be properly secured.
- The CA is self-signed. In a production environment, you would use a trusted CA.
- The implementation focuses on the core TLS functionality and omits some advanced security features.

## Usage Examples

### Server Commands

Start server with required client certificates:
```bash
python tls_server.py
```

Start server with optional client certificates:
```bash
python tls_server.py optional
```

### Client Commands

During the interactive session, you can use:
- `/info` - Get server information
- `/echo <message>` - Echo a message back from the server
- `/http` - Send a simple HTTP GET request
- `/exit` - Exit the client

## Understanding the Code

The implementation demonstrates several key concepts from the workshop:

1. **Certificate Authority**: Creating a CA and using it to sign certificates
2. **TLS Record Protocol**: Data is transmitted in encrypted TLS records
3. **TLS Handshake Protocol**: Secure connection establishment
4. **Secure Key Exchange**: Based on the principles of Diffie-Hellman
5. **Client Authentication**: Using client certificates for mutual authentication
