
# ==========================================
# SESSION 2 - FLASK GUESTBOOK WEBSITE
# ==========================================

from flask import Flask, render_template, request, redirect

# Create Flask application
app = Flask(__name__)

# Store guestbook messages
messages = []


# ==========================================
# ROUTE 1: HOME PAGE
# ==========================================

@app.route("/")
def home():
    return render_template(
        "index.html",
        messages=messages
    )


# ==========================================
# ROUTE 2: ABOUT PAGE
# ==========================================

@app.route("/about")
def about():
    return """
        <h1>About</h1>
        <p>Made at Buildathon 2</p>
        <a href="/">Home</a>
    """


# ==========================================
# ROUTE 3: DYNAMIC GREETING
# ==========================================

@app.route("/hello/<name>")
def hello(name):
    return f"""
        <h1>Hello, {name}! 👋</h1>
        <a href="/">Home</a>
    """


# ==========================================
# ROUTE 4: SIGN GUESTBOOK (POST)
# ==========================================

@app.route("/sign", methods=["POST"])
def sign():

    # Get form data
    name = request.form.get("name", "").strip()
    message = request.form.get("message", "").strip()

    # Store valid messages
    if name and message:
        messages.append({
            "name": name,
            "message": message
        })

    # Redirect to home page
    return redirect("/")


# ==========================================
# RUN FLASK APPLICATION
# ==========================================

if __name__ == "__main__":
    app.run(debug=True, port=8000)
