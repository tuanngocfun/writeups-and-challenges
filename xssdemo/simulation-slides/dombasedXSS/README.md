# DOM-Based XSS Simulation Lab: Setup & Instructions

This lab demonstrates how DOM-Based XSS works through URL parameters being injected directly into the DOM without sanitization. It includes:
- A phishing email simulation (`phishing-email.html`)
- A vulnerable simulation page (`xss-demo.html`)

---

## 🧰 Requirements

- A web browser (Chrome, Firefox, Edge)
- A local HTTP server (Python, Node.js, VSCode Live Server, etc.)
- A simple text/code editor (e.g., VSCode)

---

## 📁 Project Structure

```
/your-project-folder
├── phishing-email.html      # Fake email with malicious XSS link
└── xss-demo.html            # Vulnerable SafeBank simulation
```

---

## 🚀 How to Set Up and Run

### Option 1: Using Python's HTTP Server
```bash
cd your-project-folder
python3 -m http.server 8080
```
Then visit: [http://localhost:8080/phishing-email.html](http://localhost:8080/phishing-email.html)

### Option 2: Using VSCode Live Server Extension
1. Open the folder in VSCode.
2. Right-click `phishing-email.html` → **Open with Live Server**.
3. Browser will open with the demo.

---

## 🔬 Simulation Steps

### 1. View the Email
- Open `phishing-email.html`
- You'll see a fake phishing email with a suspicious link.

### 2. Click the Link
- The link leads to `xss-demo.html?name=<script>doEvil()</script>`
- The script inside the `name` parameter will be injected directly into the DOM

### 3. XSS Execution
- The `xss-demo.html` extracts `name` from the URL and inserts it without sanitization.
- If a `<script>` tag is included, the browser executes it.
- In this demo, a simulated alert popup shows `doEvil!`

---

## 🛡️ Learning Objective

> Understand how unvalidated URL parameters can result in DOM-Based XSS vulnerabilities.

You’ll observe:
- Differences between safe inputs vs. script injection
- How phishing emails can be used to trick users into triggering XSS

---

## 💡 Additional Notes

- This simulation is safe — no actual malicious scripts run.
- If testing in real browsers, ensure JS is enabled.
- The demo shows why **output encoding** and **input sanitization** are crucial.

---

## 📚 Further Reading

- [OWASP XSS Overview](https://owasp.org/www-community/attacks/xss/)
- [Google Web Fundamentals: XSS](https://web.dev/articles/csp)
- [PortSwigger DOM-Based XSS](https://portswigger.net/web-security/cross-site-scripting/dom-based)

---

## ✅ End of Lab

You now have a fully working simulation to demonstrate DOM-based XSS in a web application.

Feel free to modify the payloads or simulate additional attacks for educational purposes.

