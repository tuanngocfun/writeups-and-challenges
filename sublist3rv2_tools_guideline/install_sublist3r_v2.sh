
#!/bin/bash

# Exit on errors
set -e

# Define installation directory
INSTALL_DIR="sublist3rV2"

# Update system & install dependencies
echo "[+] Updating system and installing dependencies..."
sudo apt update && sudo apt install -y python3 python3-pip python3-venv git

# Remove existing installation if present
if [ -d "$INSTALL_DIR" ]; then
    echo "[!] Existing Sublist3r v2 installation found. Removing..."
    rm -rf "$INSTALL_DIR"
fi

# Clone the Sublist3r v2 repository
echo "[+] Cloning Sublist3r v2 repository..."
git clone https://github.com/hxlxmj/sublist3rV2.git "$INSTALL_DIR"

# Navigate to the directory
cd "$INSTALL_DIR"

# Create a virtual environment
echo "[+] Creating virtual environment..."
python3 -m venv venv

# Activate the virtual environment
echo "[+] Activating virtual environment..."
source venv/bin/activate

# Install required Python libraries
echo "[+] Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Set up VirusTotal API key (optional)
if [ -z "$VTAPIKEY" ]; then
    echo "[!] No VirusTotal API Key found. Would you like to set it up? (y/n)"
    read -r SET_VTAPIKEY
    if [ "$SET_VTAPIKEY" == "y" ]; then
        echo "Enter your VirusTotal API Key:"
        read -r VTAPIKEY
        echo "export VTAPIKEY=\"$VTAPIKEY\"" >> ~/.bashrc
        source ~/.bashrc
        echo "[+] VirusTotal API Key set successfully!"
    else
        echo "[!] Skipping VirusTotal API Key setup. Some features may not work."
    fi
fi

# Set up DNSdumpster API key (optional)
if [ -z "$DNSDUMPSTER_API_KEY" ]; then
    echo "[!] No DNSdumpster API Key found. Would you like to set it up? (y/n)"
    read -r SET_DNSAPIKEY
    if [ "$SET_DNSAPIKEY" == "y" ]; then
        echo "Enter your DNSdumpster API Key:"
        read -r DNSDUMPSTER_API_KEY
        echo "export DNSDUMPSTER_API_KEY=\"$DNSDUMPSTER_API_KEY\"" >> ~/.bashrc
        source ~/.bashrc
        echo "[+] DNSdumpster API Key set successfully!"
    else
        echo "[!] Skipping DNSdumpster API Key setup. Some features may not work."
    fi
fi

echo "[+] Installation complete. To run Sublist3r v2, use:"
echo "cd sublist3rV2/ && source venv/bin/activate && python sublist3r.py -h"
