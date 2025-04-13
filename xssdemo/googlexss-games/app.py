# app.py
from flask import Flask, request, render_template, render_template_string, make_response
import os

# Initialize Flask app
# Flask automatically looks for 'templates' folder
# Flask automatically serves 'static' folder at '/static' URL path
app = Flask(__name__)

# --- Level 1: Reflected XSS ---
@app.route('/level1/', methods=['GET'])
def level1():
    # Headers and footers (kept similar to original)
    page_header = """<!doctype html>
<html>
  <head>
    <script src="/static/game-frame.js"></script>
    <link rel="stylesheet" href="/static/game-frame-styles.css" />
  </head>
  <body id="level1">
    <img src="/static/logos/level1.png">
    <div>
"""
    page_footer = """
    </div>
  </body>
</html>
"""
    main_page_markup = """
<form action="" method="GET">
  <input id="query" name="query" value="Enter query here..." onfocus="this.value=''">
  <input id="button" type="submit" value="Search">
</form>
"""
    # Get query parameter
    query = request.args.get('query')

    # Build response content (VULNERABLE: uses query directly)
    if not query:
        content = page_header + main_page_markup + page_footer
    else:
        # VULNERABLE: query is directly embedded in the HTML string.
        message = f"Sorry, no results were found for <b>{query}</b>."
        message += " <a href='/level1/'>Try again</a>."
        content = page_header + message + page_footer

    # Create response and disable XSS protection (like original)
    response = make_response(content)
    response.headers['X-XSS-Protection'] = '0'
    return response

# --- Level 2: Stored XSS ---
@app.route('/level2/', methods=['GET'])
def level2():
    # Renders the index.html for level 2
    # Vulnerability is client-side (localStorage + innerHTML)
    return render_template('level2/index.html')

# --- Level 3: DOM-based XSS ---
@app.route('/level3/', methods=['GET'])
def level3():
    # Renders the index.html for level 3
    # Vulnerability is client-side (location.hash + jQuery .html())
    return render_template('level3/index.html')

# --- Level 4: DOM-based XSS with Timer ---
@app.route('/level4/', methods=['GET'])
def level4():
    timer = request.args.get('timer')

    # Render index or timer page
    if not timer:
        content = render_template('level4/index.html')
    else:
        # VULNERABLE: timer value passed directly to template, used in JS
        content = render_template('level4/timer.html', timer=timer)

    # Create response and disable XSS protection (like original)
    response = make_response(content)
    response.headers['X-XSS-Protection'] = '0'
    return response

# --- Level 5: Reflected XSS via URL parameters ---
# Using a path converter to handle different pages within level 5
@app.route('/level5/', defaults={'path': ''}, methods=['GET'])
@app.route('/level5/<path:path>', methods=['GET'])
def level5(path):
    next_url = request.args.get('next') # Get the 'next' parameter

    if "signup" in path:
        # VULNERABLE: 'next' passed directly to template for href
        return render_template('level5/signup.html', next=next_url)
    elif "confirm" in path:
        # VULNERABLE: 'next' passed directly to template for JS redirect
        # Default redirect back to level5 welcome if 'next' is missing
        safe_next = next_url if next_url else '/level5/'
        return render_template('level5/confirm.html', next=safe_next)
    else: # Welcome page
        return render_template('level5/welcome.html')

# --- Level 6: DOM-based XSS with external script ---
@app.route('/level6/', methods=['GET'])
def level6_frame():
    """Serves the page that contains the iframe for Level 6."""
    # Update the default value in the input field if needed
    initial_iframe_src = '/level6_content/' # Matches the iframe src
    return render_template('level6/frame.html')

# NEW ROUTE: Serves the actual content for Level 6 (goes inside iframe)
@app.route('/level6_content/', methods=['GET'])
def level6():
    # Renders the index.html for level 6
    # Vulnerability is client-side (location.hash + script src injection)
    return render_template('level6/index.html')

# --- Home Route (Optional) ---
# Provides links to all levels
@app.route('/')
def home():
    return """
    <!doctype html>
    <html>
      <head><title>XSS Simulation Labs</title></head>
      <body>
        <h1>XSS Simulation Labs</h1>
        <p>Select a level:</p>
        <ul>
            <li><a href="/level1/">Level 1 - Reflected XSS</a></li>
            <li><a href="/level2/">Level 2 - Stored XSS (Client-side)</a></li>
            <li><a href="/level3/">Level 3 - DOM XSS (Hash)</a></li>
            <li><a href="/level4/">Level 4 - DOM XSS (Timer)</a></li>
            <li><a href="/level5/">Level 5 - Reflected XSS (Redirect)</a></li>
            <li><a href="/level6/">Level 6 - DOM XSS (Script Gadget)</a></li>
        </ul>
        <hr>
        <p><b>Warning:</b> This application contains intentional vulnerabilities for educational purposes ONLY. Do not deploy this code.</p>
      </body>
    </html>
    """

# --- Run the Flask App ---
if __name__ == '__main__':
    # Runs the development server
    # debug=True enables auto-reloading and provides debugging information
    # host='0.0.0.0' makes it accessible on your network (optional)
    app.run(debug=True, host='0.0.0.0', port=5001)