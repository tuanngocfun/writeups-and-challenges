# 💥 Stored XSS Attack Demo (Educational Lab)

This project demonstrates a **Stored Cross-Site Scripting (XSS)** attack using a vulnerable PHP web application connected to a MySQL database. It includes both **vulnerable** and **safe** versions for educational purposes.

---

## 🧰 Tech Stack

- PHP 8 + Apache (via Docker)
- MySQL 5.7
- PHPMyAdmin (optional)
- Docker Compose
- HTML/CSS/JavaScript

---

## 🚀 Quick Start

### 📁 1. Clone or Download the Project

```bash
git clone https://github.com/tuanngocfun/xss-lab.git
cd xss-lab
```

### 🐳 2. Start the Containers

```bash
docker-compose up -d
```

This will:
- Run PHP + Apache server at [http://localhost:8080](http://localhost:8080)
- Run PHPMyAdmin at [http://localhost:8081](http://localhost:8081)

### 💾 3. Seed the Database with Test Data

```bash
docker exec -i xss-db mysql -u root -prootpass xss_demo < seed.sql
```

This will insert both **legit questions** and **malicious XSS payloads** into the `questions` table.

---

## 🌐 URLs to Access

| Service         | URL                                 |
|----------------|--------------------------------------|
| Vulnerable App  | http://localhost:8080                |
| Safe Version    | http://localhost:8080/index_safe.php |
| PHPMyAdmin      | http://localhost:8081                |

- MySQL User: `root`
- Password: `rootpass`

---

## 🔍 Project Structure

```
xss-lab/
├── docker-compose.yml        # Docker config
├── seed.sql                  # Sample data with XSS payloads
└── src/
    ├── index.php             # Vulnerable app
    ├── index_safe.php        # Secure version (sanitized input)
    ├── config.php            # DB connection
    └── doevil.js             # Simulated malicious script
```

---

## ✍️ Submit a Question

Submit this payload to simulate an attack:

```html
<script>doEvil()</script>
```

Or try loading external malicious JS:

```html
<script src="doevil.js"></script><script>doEvil()</script>
```

Try more:
- `<img src=x onerror=alert('img xss')>`
- `<svg onload=alert('svg xss')>`

---

## ✅ Secure Version

Visit `index_safe.php` to see how sanitizing input with `htmlspecialchars()` can prevent XSS:

```php
$question = htmlspecialchars($_POST['message'], ENT_QUOTES, 'UTF-8');
```

---

## 📸 Screenshots (Optional)

- ✅ Normal submission
- 🚨 Script execution from XSS
- ✅ Sanitized version not executing

_Add screenshots here if needed._

---

## 🛀 To Stop and Clean

```bash
docker-compose down
```

---

## ⚠️ Disclaimer

> This project is for **educational and ethical hacking** purposes only.
> Do **NOT** deploy this setup to the public internet.

---

## 📚 Reference

- [OWASP XSS Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
- [PHP Manual – htmlspecialchars](https://www.php.net/manual/en/function.htmlspecialchars.php)

---

