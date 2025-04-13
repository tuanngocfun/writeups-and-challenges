// server.js - A simple Express server for XSS demonstration with request logging
const express = require('express');
const path = require('path');
const fs = require('fs');
const morgan = require('morgan');
const bodyParser = require('body-parser');
const app = express();
const port = 3000;

// Create logs directory if it doesn't exist
const logsDir = path.join(__dirname, 'logs');
if (!fs.existsSync(logsDir)) {
  fs.mkdirSync(logsDir);
}

// Create a write stream for access logs
const accessLogStream = fs.createWriteStream(
  path.join(logsDir, 'access.log'), 
  { flags: 'a' }
);

// Setup request logging to console and file
app.use(morgan('dev')); // Log to console
app.use(morgan('combined', { stream: accessLogStream })); // Log to file

// Parse URL-encoded bodies and JSON
app.use(bodyParser.urlencoded({ extended: true }));
app.use(bodyParser.json());

// Custom middleware to log request details
app.use((req, res, next) => {
  const timestamp = new Date().toISOString();
  
  console.log('\n----- XSS LAB REQUEST -----');
  console.log(`Timestamp: ${timestamp}`);
  console.log(`IP: ${req.ip}`);
  console.log(`Method: ${req.method}`);
  console.log(`URL: ${req.url}`);
  console.log('Query Parameters:');
  console.log(req.query);
  
  // Log cookies if present
  if (req.headers.cookie) {
    console.log('Cookies:');
    console.log(req.headers.cookie);
  }
  
  // Log request body if present and not GET request
  if (req.method !== 'GET' && Object.keys(req.body).length > 0) {
    console.log('Request Body:');
    console.log(req.body);
  }
  
  // Log request headers
  console.log('Headers:');
  console.log(req.headers);
  console.log('---------------------------\n');
  
  next();
});

// Serve static files from the 'public' directory
app.use(express.static(path.join(__dirname, 'public')));

/* 
  =======================================================
  1) Reflected XSS endpoint
  =======================================================
*/
app.get('/reflect', (req, res) => {
  const name = req.query.name || '';
  res.send(`
    <!DOCTYPE html>
    <html>
    <head>
      <title>Reflected XSS Demo</title>
    </head>
    <body>
      <h1>Reflected XSS Demo</h1>
      <p>Hello, ${name}!</p>
      <form action="/reflect" method="get">
        <input type="text" name="name" placeholder="Enter your name">
        <button type="submit">Submit</button>
      </form>
    </body>
    </html>
  `);
});

/* 
  =======================================================
  2) DOM-Based XSS endpoint
  =======================================================
*/
app.get('/dom', (req, res) => {
  res.send(`
    <!DOCTYPE html>
    <html>
    <head>
      <title>DOM-Based XSS Demo</title>
    </head>
    <body>
      <h1>DOM-Based XSS Demo</h1>
      <div id="output"></div>
      <script>
        function escapeHtml(s) {
          var div = document.createElement('div');
          div.innerHTML = s;
          var scripts = div.getElementsByTagName('script');
          for (var i = 0; i < scripts.length; ++i) {
            scripts[i].parentNode.removeChild(scripts[i]);
          }
          return div.innerHTML;
        }
        
        const urlParams = new URLSearchParams(window.location.search);
        const userInput = urlParams.get('input');
        
        if (userInput) {
          // Attempt to remove <script> tags, but might not be perfect
          document.getElementById('output').innerHTML = escapeHtml(userInput);
        }
      </script>
      <form>
        <input type="text" name="input" placeholder="Enter some text">
        <button type="submit">Submit</button>
      </form>
    </body>
    </html>
  `);
});

/* 
  =======================================================
  3) ParseInt vulnerability demo
     - Vulnerable code that injects user data unescaped.
     - parseInt only extracts the integer, but the rest
       of the string is still there if we inject it into
       the DOM as HTML.
  =======================================================
*/
app.get('/parseint', (req, res) => {
  res.send(`
    <!DOCTYPE html>
    <html>
    <head>
      <title>ParseInt Vulnerability Demo</title>
    </head>
    <body>
      <h1>ParseInt Vulnerability Demo</h1>
      <div id="result"></div>
      <script>
        function fillSlot(data) {
            const container = document.getElementById('result');
            // Insert the payload into the container
            container.innerHTML = "Processed data: " + data;
            
            // Find any script elements within the container
            const scripts = container.querySelectorAll('script');
            scripts.forEach(script => {
            // Create a new script element
            const newScript = document.createElement('script');
            // Copy the inline script content
            newScript.text = script.textContent;
            // Append the new script to the document to execute it
            document.body.appendChild(newScript);
            });
        }
        
        // Original code remains unchanged
        const urlParams = new URLSearchParams(window.location.search);
        const userdata = urlParams.get('id');
        
        if (userdata) {
            var slotId = parseInt(userdata, 10);
            console.log("Parsed slotId:", slotId);
            fillSlot(userdata);
        }
    </script>

      <form>
        <input type="text" name="id" placeholder="Enter an ID number">
        <button type="submit">Submit</button>
      </form>
    </body>
    </html>
  `);
});

/* 
  =======================================================
  4) jQuery vulnerability demo
  =======================================================
*/
app.get('/jquery', (req, res) => {
  res.send(`
    <!DOCTYPE html>
    <html>
    <head>
      <title>jQuery Vulnerability Demo</title>
      <script src="https://code.jquery.com/jquery-3.6.0.min.js"></script>
    </head>
    <body>
      <h1>jQuery Vulnerability Demo</h1>
      <div id="warning404" class="errorURL"></div>
      <script>
        $(document).ready(function() {
          const urlParams = new URLSearchParams(window.location.search);
          const errorMessage = urlParams.get('error');
          
          if (errorMessage) {
            // Directly injecting user input into HTML -> vulnerable
            $("#warning404.errorURL").html(errorMessage);
          }
        });
      </script>
      <form>
        <input type="text" name="error" placeholder="Enter error message">
        <button type="submit">Submit</button>
      </form>
    </body>
    </html>
  `);
});

/* 
  =======================================================
  5) Stored XSS demo (in-memory "database")
  =======================================================
*/
const messages = [];

app.get('/stored', (req, res) => {
  let messagesHtml = '';
  messages.forEach(msg => {
    // Directly inject message with no escaping
    messagesHtml += `<div class="message">${msg}</div>`;
  });

  res.send(`
    <!DOCTYPE html>
    <html>
    <head>
      <title>Stored XSS Demo</title>
      <style>
        .message {
          border: 1px solid #ccc;
          padding: 10px;
          margin: 10px 0;
        }
      </style>
    </head>
    <body>
      <h1>Stored XSS Demo</h1>
      <h2>Post a Message:</h2>
      <form action="/post-message" method="post">
        <textarea name="message" rows="4" cols="50"></textarea><br>
        <button type="submit">Post Message</button>
      </form>
      <h2>Messages:</h2>
      <div id="messages">
        ${messagesHtml}
      </div>
    </body>
    </html>
  `);
});

app.post('/post-message', (req, res) => {
  const message = req.body.message;
  if (message) {
    messages.push(message);
    console.log(`[Stored XSS] New message added: ${message}`);
  }
  res.redirect('/stored');
});

/* 
  =======================================================
  6) CSRF/Cookie Demo
  =======================================================
*/
app.get('/login', (req, res) => {
  res.send(`
    <!DOCTYPE html>
    <html>
    <head>
      <title>Login Demo</title>
    </head>
    <body>
      <h1>Login</h1>
      <form action="/process-login" method="post">
        <div>
          <label for="username">Username:</label>
          <input type="text" id="username" name="username" value="admin">
        </div>
        <div>
          <label for="password">Password:</label>
          <input type="password" id="password" name="password" value="password">
        </div>
        <button type="submit">Login</button>
      </form>
    </body>
    </html>
  `);
});

app.post('/process-login', (req, res) => {
  const { username, password } = req.body;
  // Simple mock login - NEVER do this in production
  if (username === 'admin' && password === 'password') {
    res.cookie('user', 'admin', { maxAge: 900000, httpOnly: false });
    res.redirect('/profile');
  } else {
    res.send('Invalid credentials');
  }
});

app.get('/profile', (req, res) => {
  res.send(`
    <!DOCTYPE html>
    <html>
    <head>
      <title>User Profile</title>
    </head>
    <body>
      <h1>User Profile</h1>
      <p>Welcome back! This is your profile page.</p>
      <script>
        // Check if user is logged in
        if (!document.cookie.includes('user=admin')) {
          alert('Not logged in!');
          window.location.href = '/login';
        }
      </script>
    </body>
    </html>
  `);
});

/* 
  =======================================================
  Index page listing all demos
  =======================================================
*/
app.get('/', (req, res) => {
  res.send(`
    <!DOCTYPE html>
    <html>
    <head>
      <title>XSS Attack Lab</title>
      <style>
        body {
          font-family: Arial, sans-serif;
          line-height: 1.6;
          margin: 0;
          padding: 20px;
          max-width: 800px;
          margin: 0 auto;
        }
        h1 {
          border-bottom: 2px solid #eee;
          padding-bottom: 10px;
        }
        ul {
          padding-left: 20px;
        }
        li {
          margin-bottom: 10px;
        }
        .warning {
          background-color: #fff3cd;
          border-left: 4px solid #ffc107;
          padding: 10px;
          margin-bottom: 20px;
        }
      </style>
    </head>
    <body>
      <h1>XSS Attack Lab</h1>
      <div class="warning">
        <strong>Educational Purpose Only:</strong> This lab is designed for educational purposes to understand web security vulnerabilities.
      </div>
      
      <h2>Available Demos:</h2>
      <ul>
        <li><a href="/reflect">Reflected XSS</a> - Demonstrates reflection of user input from query parameters</li>
        <li><a href="/dom">DOM-Based XSS</a> - Shows DOM manipulation vulnerabilities</li>
        <li><a href="/parseint">ParseInt Vulnerability</a> - Demonstrates parseInt function vulnerability</li>
        <li><a href="/jquery">jQuery Manipulation</a> - Shows jQuery HTML method vulnerabilities</li>
        <li><a href="/stored">Stored XSS</a> - Demonstrates persistent XSS attacks</li>
        <li><a href="/login">CSRF/Cookie Demo</a> - Shows cookie security and CSRF concepts</li>
      </ul>
      
      <h2>Server Logs:</h2>
      <p>All requests to this server are being logged to the console and to 'logs/access.log'</p>
    </body>
    </html>
  `);
});

// Start the server
app.listen(port, () => {
  console.log(`
  ╔═══════════════════════════════════════════════════════════╗
  ║                                                           ║
  ║              XSS VULNERABILITY LAB SERVER                 ║
  ║                                                           ║
  ╠═══════════════════════════════════════════════════════════╣
  ║                                                           ║
  ║  Server running at: http://localhost:${port}                 ║
  ║  All requests are being logged to console                 ║
  ║  and to logs/access.log                                   ║
  ║                                                           ║
  ║  EDUCATIONAL PURPOSES ONLY                                ║
  ║                                                           ║
  ╚═══════════════════════════════════════════════════════════╝
  `);
});
