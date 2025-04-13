const express = require('express');
const app = express();
const port = 3000;

// Middleware to parse URL-encoded bodies
app.use(express.urlencoded({ extended: true }));

// Home route with vulnerable links
app.get('/', (req, res) => {
  res.send(`
    <!DOCTYPE html>
    <html>
    <head>
      <title>XSS Vulnerability Demonstration</title>
    </head>
    <body>
      <h1>XSS Vulnerability Lab</h1>
      <p>Vulnerable Input Scenarios:</p>
      <form action="/vulnerable" method="get">
        <input type="text" name="user_input" placeholder="Enter input">
        <input type="submit" value="Submit">
      </form>
      <div>
        <h2>Vulnerability Scenarios:</h2>
        <ul>
          <li><a href="/vulnerable?user_input=<script>alert('Client-Side XSS');</script>">Client-Side XSS</a></li>
        </ul>
      </div>
    </body>
    </html>
  `);
});

// Vulnerable route directly inserting user input
app.get('/vulnerable', (req, res) => {
  const userInput = req.query.user_input || '';
  
  res.send(`
    <!DOCTYPE html>
    <html>
    <head>
      <title>Vulnerable Input Display</title>
    </head>
    <body>
      <h1>Unfiltered User Input</h1>
      
      <!-- Direct HTML Insertion Vulnerability -->
      <div id="user-input">
        User Input: ${userInput}
      </div>
            
      <!-- JavaScript Insertion Vulnerability -->
      <script>
        var userControlledData = "${userInput}";
        document.write('<div>Dynamically Written: ' + userControlledData + '</div>');
      </script>
    </body>
    </html>
  `);
});

// Start the server
app.listen(port, () => {
  console.log(`Vulnerable XSS Server running on http://localhost:${port}`);
});