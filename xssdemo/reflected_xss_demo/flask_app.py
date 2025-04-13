from flask import Flask, request, make_response

app = Flask(__name__)

@app.route('/')
def index():
    # Retrieve user input from the query parameter "name"
    user_input = request.args.get('name', '')
    # Vulnerable: Directly embedding unsanitized user input into the HTML output
    html= f"""
    <html>
      <head>
        <title>Welcome</title>
      </head>
      <body>
        <h1>Welcome {user_input}</h1>
      </body>
    </html>
    """
    # Set a non-HttpOnly cookie (accessible via JS)
    response = make_response(html)
    response.set_cookie("session", "session_abc123")
    return response

if __name__ == '__main__':
    app.run(debug=True)
