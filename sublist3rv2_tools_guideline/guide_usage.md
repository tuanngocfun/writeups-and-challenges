# **Sublist3r v2 - Usage Guide**

## **Introduction**
Sublist3r v2 is a powerful subdomain enumeration tool designed for penetration testers and security researchers. It automates the process of discovering subdomains using multiple search engines and external data sources.

---

## **Installation**

### **Prerequisites**
Before installing Sublist3r v2, ensure your system has the following:
- **Python 3.x** (Recommended: Python 3.8+)
- **Git**
- **pip** (Python Package Installer)
- **Virtual Environment** (venv)

### **Installation Steps**
#### **1. Clone the Repository**
```bash
cd ~/ethical-hacking/lab  # Navigate to your working directory
git clone https://github.com/hxlxmj/sublist3rV2.git
cd sublist3rV2
```

#### **2. Create and Activate a Virtual Environment**
```bash
python3 -m venv venv
source venv/bin/activate  # For Linux/macOS
venv\Scripts\activate    # For Windows
```

#### **3. Install Dependencies**
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

#### **4. Set API Keys (Optional but Recommended)**
- **VirusTotal API Key**
```bash
echo 'export VTAPIKEY="your_api_key_here"' >> ~/.bashrc
source ~/.bashrc
```
- **DNSdumpster API Key**
```bash
echo 'export DNSDUMPSTER_API_KEY="your_api_key_here"' >> ~/.bashrc
source ~/.bashrc
```

---

## **Basic Usage**

### **1. Enumerate Subdomains for a Domain**
```bash
python sublist3r.py -d example.com
```

### **2. Save Results to a File**
```bash
python sublist3r.py -d example.com -o example_subdomains.txt
```

### **3. Enable Verbose Mode for Detailed Output**
```bash
python sublist3r.py -d example.com -v
```

### **4. Use Brute Force Module**
```bash
python sublist3r.py -d example.com -b
```

### **5. Scan Found Subdomains for Open Ports**
```bash
python sublist3r.py -d example.com -p 80,443,8080
```

### **6. Use Multiple Search Engines**
```bash
python sublist3r.py -d example.com -e google,bing,yahoo
```

### **7. Adjust Number of Threads for Faster Execution**
```bash
python sublist3r.py -d example.com -t 30
```

---

## **Command Line Options**

| Option | Description |
|--------|-------------|
| `-d, --domain` | Domain name to enumerate subdomains |
| `-b, --bruteforce` | Enable the subbrute brute-force module |
| `-p, --ports` | Scan found subdomains against specified ports |
| `-v, --verbose` | Enable verbosity for detailed output |
| `-t, --threads` | Number of threads to use for enumeration |
| `-e, --engines` | Specify search engines to use (comma-separated) |
| `-o, --output` | Save the results to a text file |
| `-n, --no-color` | Disable colored output |

---

## **Example Scenarios**

### **Scenario 1: Full Subdomain Enumeration with Output to File**
```bash
python sublist3r.py -d target.com -v -t 50 -o target_subdomains.txt
```
### **Scenario 2: Brute-Force and Open Port Scanning**
```bash
python sublist3r.py -d target.com -b -p 80,443,8080 -v
```
### **Scenario 3: Using Only Google and Bing for Subdomain Enumeration**
```bash
python sublist3r.py -d target.com -e google,bing -v
```

---

## **Troubleshooting**

### **1. Virtual Environment Not Found**
- **Error:** `venv/bin/activate: No such file or directory`
- **Fix:** Ensure you are in the correct directory (`cd sublist3rV2`) and recreate the virtual environment:
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```

### **2. API Key Not Set for VirusTotal or DNSdumpster**
- **Error:** `DNSDUMPSTER_API_KEY environment variable is not set.`
- **Fix:** Set the API key as described in the installation steps.

### **3. ImportError: No Module Named 'requests'**
- **Error:** `ModuleNotFoundError: No module named 'requests'`
- **Fix:** Reinstall dependencies:
  ```bash
  pip install -r requirements.txt
  ```

---

## **Additional Resources**
- [Sublist3r v2 GitHub Repository](https://github.com/hxlxmj/sublist3rV2)
- [VirusTotal API Documentation](https://developers.virustotal.com/)
- [DNSdumpster](https://dnsdumpster.com/)

---

## **Conclusion**
Sublist3r v2 is an excellent tool for **quick and automated subdomain discovery**. By leveraging multiple search engines and APIs, it enhances the reconnaissance phase for security researchers. This guide provides the necessary steps to **install, configure, and use Sublist3r v2 efficiently**.


