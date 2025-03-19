import socket
import ssl
import json
import time
import sys
import os

class TLSClient:
    def __init__(self, host='127.0.0.1', port=65432):
        self.host = host
        self.port = port
        self.socket = None
        
        # Check if certificates exist
        if not os.path.exists('certs/ca.crt'):
            print("Error: Certificates not found. Please run the server first to generate certificates.")
            sys.exit(1)

    def connect(self, use_client_cert=True):
        """Connect to the TLS server"""
        # Create SSL context
        context = ssl.create_default_context(ssl.Purpose.SERVER_AUTH)
        
        # Load CA certificate to verify server
        context.load_verify_locations(cafile='certs/ca.crt')
        
        # Load client certificate if required
        if use_client_cert:
            context.load_cert_chain(certfile='certs/client.workshop.local.crt',
                                   keyfile='certs/client.workshop.local.key')
        
        # Create socket and connect
        try:
            # Create regular socket
            plain_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            
            # Wrap with TLS
            self.socket = context.wrap_socket(plain_socket, 
                                             server_hostname='server.workshop.local')
            
            # Connect to server
            self.socket.connect((self.host, self.port))
            
            # Get server certificate info
            cert = self.socket.getpeercert()
            subject = dict(x[0] for x in cert['subject'])
            
            print("Connected to server successfully!")
            print(f"Server certificate CN: {subject.get('commonName')}")
            print(f"Issuer: {dict(x[0] for x in cert['issuer']).get('commonName')}")
            print(f"Using client certificate: {'Yes' if use_client_cert else 'No'}")
            
            return True
        
        except ssl.SSLCertVerificationError as e:
            print(f"Certificate verification failed: {e}")
        except ssl.SSLError as e:
            print(f"SSL error: {e}")
        except socket.error as e:
            print(f"Socket error: {e}")
        except Exception as e:
            print(f"Connection error: {e}")
        
        return False

    def send_json(self, data):
        """Send JSON data to the server"""
        if not self.socket:
            print("Not connected to any server")
            return None
        
        try:
            # Convert to JSON and send
            json_data = json.dumps(data).encode('utf-8')
            self.socket.sendall(json_data)
            
            # Receive response
            response = self.socket.recv(4096)
            try:
                return json.loads(response.decode('utf-8'))
            except json.JSONDecodeError:
                return response.decode('utf-8')
        
        except Exception as e:
            print(f"Error sending data: {e}")
            return None

    def send_text(self, message):
        """Send plain text to the server"""
        if not self.socket:
            print("Not connected to any server")
            return None
        
        try:
            # Send text
            self.socket.sendall(message.encode('utf-8'))
            
            # Receive response
            response = self.socket.recv(4096)
            return response.decode('utf-8')
        
        except Exception as e:
            print(f"Error sending data: {e}")
            return None

    def close(self):
        """Close the connection"""
        if self.socket:
            self.socket.close()
            self.socket = None
            print("Connection closed")

def interactive_client():
    """Run an interactive client session"""
    client = TLSClient()
    
    # Ask about client certificate
    use_cert = input("Use client certificate for authentication? (y/n): ").lower() == 'y'
    
    # Connect to server
    if not client.connect(use_client_cert=use_cert):
        print("Failed to connect. Exiting.")
        return
    
    print("\nConnected to TLS server. Type 'exit' to quit.")
    print("Available commands:")
    print("  /info - Get server information")
    print("  /echo <message> - Echo message back from server")
    print("  /http - Send HTTP GET request")
    print("  /exit - Exit the client")
    
    try:
        while True:
            command = input("\nCommand: ").strip()
            
            if command.lower() in ['/exit', 'exit', 'quit']:
                break
            
            elif command.lower() == '/info':
                response = client.send_json({"type": "info"})
                print("Server info:", response)
            
            elif command.lower().startswith('/echo '):
                message = command[6:]  # Remove '/echo ' prefix
                response = client.send_json({
                    "type": "echo",
                    "message": message
                })
                print("Echo response:", response)
            
            elif command.lower() == '/http':
                response = client.send_text("GET / HTTP/1.1\r\nHost: localhost\r\n\r\n")
                print("HTTP Response:")
                print(response)
            
            else:
                # Send as plain text by default
                response = client.send_text(command)
                print("Response:", response)
    
    except KeyboardInterrupt:
        print("\nInterrupted by user")
    finally:
        client.close()

if __name__ == "__main__":
    interactive_client()
