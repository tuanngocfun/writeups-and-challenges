import socket
import ssl
import threading
import json
import time
import os

class TLSServer:
    def __init__(self, host='127.0.0.1', port=65432):
        self.host = host
        self.port = port
        self.clients = {}  # Store client connections
        
        # Check if certificates exist, if not generate them
        if not os.path.exists('certs/ca.crt'):
            print("Certificates not found. Generating new certificates...")
            from ca_certificate_generator import create_ca, create_certificate
            import ipaddress
            
            ca_key, ca_cert = create_ca()
            create_certificate("server.workshop.local", ca_key, ca_cert, is_server=True)
            create_certificate("client.workshop.local", ca_key, ca_cert, is_server=False)

    def handle_client(self, conn, addr):
        """Handle client connection"""
        client_id = f"{addr[0]}:{addr[1]}"
        self.clients[client_id] = conn
        
        try:
            print(f"Client connected: {client_id}")
            
            # Get client certificate info
            cert = conn.getpeercert()
            if cert:
                subject = dict(x[0] for x in cert['subject'])
                print(f"Connected to client with CN: {subject.get('commonName')}")
            
            while True:
                data = conn.recv(1024)
                if not data:
                    break
                
                # Try to decode as JSON
                try:
                    message = json.loads(data.decode('utf-8'))
                    print(f"Received JSON: {message}")
                    
                    # Process message based on type
                    if message.get('type') == 'echo':
                        response = {
                            'type': 'echo_response',
                            'message': message.get('message', ''),
                            'timestamp': time.time()
                        }
                    elif message.get('type') == 'info':
                        response = {
                            'type': 'server_info',
                            'server_time': time.time(),
                            'server_name': 'Workshop TLS Server',
                            'clients_connected': len(self.clients),
                            'secure': True
                        }
                    else:
                        response = {
                            'type': 'unknown_request',
                            'error': 'Unknown request type',
                            'timestamp': time.time()
                        }
                    
                    # Send response
                    conn.sendall(json.dumps(response).encode('utf-8'))
                
                except json.JSONDecodeError:
                    # Handle as plain text
                    request = data.decode('utf-8').strip()
                    print(f"Received plain text: {request}")
                    
                    # Simple HTTP response if it looks like an HTTP request
                    if request.startswith('GET') or request.startswith('POST'):
                        http_response = """HTTP/1.1 200 OK
Content-Type: text/html

<!DOCTYPE html>
<html>
<head>
    <title>Secure TLS Server</title>
</head>
<body>
    <h1>Hello from Secure TLS Server!</h1>
    <p>This connection is secured with TLS.</p>
</body>
</html>
"""
                        conn.sendall(http_response.encode('utf-8'))
                    else:
                        # Echo back for other text
                        conn.sendall(f"Server received: {request}".encode('utf-8'))
        
        except ssl.SSLError as e:
            print(f"SSL Error with client {client_id}: {e}")
        except ConnectionResetError:
            print(f"Connection reset by client {client_id}")
        except Exception as e:
            print(f"Error handling client {client_id}: {e}")
        finally:
            # Clean up
            conn.close()
            if client_id in self.clients:
                del self.clients[client_id]
            print(f"Client disconnected: {client_id}")

    def start(self, require_client_cert=True):
        """Start the TLS server"""
        # Create SSL context
        context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
        
        # Load server certificate and private key
        context.load_cert_chain(certfile='certs/server.workshop.local.crt', 
                                keyfile='certs/server.workshop.local.key')
        
        # Load CA certificate to verify client certificates
        context.load_verify_locations(cafile='certs/ca.crt')
        
        # Set whether to require client certificate
        if require_client_cert:
            context.verify_mode = ssl.CERT_REQUIRED
        else:
            context.verify_mode = ssl.CERT_OPTIONAL
        
        # Create socket and bind
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
            server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server_socket.bind((self.host, self.port))
            server_socket.listen(5)
            
            print(f"TLS Server listening on {self.host}:{self.port}")
            print(f"Client certificate verification: {'Required' if require_client_cert else 'Optional'}")
            
            try:
                while True:
                    # Accept connection
                    client_socket, addr = server_socket.accept()
                    
                    # Wrap socket with TLS
                    try:
                        tls_socket = context.wrap_socket(client_socket, server_side=True)
                        
                        # Start a new thread to handle the client
                        client_thread = threading.Thread(
                            target=self.handle_client,
                            args=(tls_socket, addr)
                        )
                        client_thread.daemon = True
                        client_thread.start()
                    
                    except ssl.SSLError as e:
                        print(f"SSL handshake failed: {e}")
                        client_socket.close()
            
            except KeyboardInterrupt:
                print("Server shutting down...")
            finally:
                server_socket.close()

if __name__ == "__main__":
    # First argument can be used to toggle client cert requirement
    import sys
    require_client_cert = True
    if len(sys.argv) > 1 and sys.argv[1].lower() == 'optional':
        require_client_cert = False
    
    server = TLSServer()
    server.start(require_client_cert=require_client_cert)
