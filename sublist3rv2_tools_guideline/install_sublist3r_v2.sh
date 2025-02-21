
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

## **Command Line Options with Examples**

| Option             | Description                                     | Example |
| ------------------ | ----------------------------------------------- | ------- |
| `-d, --domain`     | Domain name to enumerate subdomains             | `python sublist3r.py -d example.com` |
| `-b, --bruteforce` | Enable the subbrute brute-force module          | `python sublist3r.py -d example.com -b` |
| `-p, --ports`      | Scan found subdomains against specified ports   | `python sublist3r.py -d example.com -p 80,443` |
| `-v, --verbose`    | Enable verbosity for detailed output            | `python sublist3r.py -d example.com -v` |
| `-t, --threads`    | Number of threads to use for enumeration        | `python sublist3r.py -d example.com -t 30` |
| `-e, --engines`    | Specify search engines to use (comma-separated) | `python sublist3r.py -d example.com -e google,bing,virustotal` |
| `-o, --output`     | Save the results to a text file                 | `python sublist3r.py -d example.com -o results.txt` |
| `-n, --no-color`   | Disable colored output                          | `python sublist3r.py -d example.com -n` |

---

## **Example Commands**

Here are practical examples to illustrate usage:

- **Basic Subdomain Enumeration:**

```bash
python sublist3r.py -d example.com
```

Enumerates subdomains for example.com using default sources.

- **Verbose Mode with Output File:**

```bash
python sublist3r.py -d example.com -v -o subdomains.txt
```

Displays real-time results and saves them to subdomains.txt.

- **Specific Search Engines:**

```bash
python sublist3r.py -d example.com -e google,bing,virustotal
```

Limits enumeration to Google, Bing, and VirusTotal for targeted results.

- **Brute-Force with Port Scanning:**

```bash
python sublist3r.py -d example.com -b -p 80,443
```

Enables brute force and scans found subdomains for ports 80 and 443.

- **Multi-Threaded Brute-Force:**

```bash
python sublist3r.py -d example.com -b -t 30
```

Uses 30 threads for faster brute-force enumeration.

---

## **Enhancements in Version 2**

Sublist3r v2 introduces several improvements over its predecessor:

- **VirusTotal Integration**: Resolved API issues, enhancing reliability and data retrieval from VirusTotal.
- **ShrewdEye Addition**: A new feature for broader subdomain discovery, credited to zzzteph (GitHub: zzzteph). It is likely integrated by default, expanding the enumeration scope without additional user input.
- **Refined Enumerators**: Optimized modules for search engines, improving efficiency and error handling.
- **Advanced Port Scanning**: Enhanced capabilities for scanning found subdomains, complementing enumeration with network service insights.

These enhancements make Sublist3r v2 a more robust tool for security professionals, particularly in identifying hidden subdomains that could be potential entry points for attacks.

---

## **Conclusion**

Sublist3r v2 is an excellent tool for **quick and automated subdomain discovery**. By leveraging multiple search engines and APIs, it enhances the reconnaissance phase for security researchers. This guide provides the necessary steps to **install, configure, and use Sublist3r v2 efficiently**.

For further reading:

- [Sublist3r v2 GitHub Repository](https://github.com/hxlxmj/sublist3rV2)
- [VirusTotal API Documentation](https://developers.virustotal.com/)
- [DNSdumpster](https://dnsdumpster.com/)

