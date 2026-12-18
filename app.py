import os
import re

from flask import Flask, render_template, request

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024  # Keep public form submissions small.

projects = [
    {
        "title": "Chest X-Ray Classifier",
        "icon": "🩻",
        "description": "A CNN-based system for detecting pneumonia from chest X-ray images.",
        "tech_stack": "Python • PyTorch • OpenCV • Flask",
        "domain": "Computer Vision",
        "link": "https://github.com/sitijbiswal-debug"
    },
    {
        "title": "Resume Parsing Chatbot",
        "icon": "🤖",
        "description": "An NLP application that extracts important skills and experience from resumes.",
        "tech_stack": "Python • spaCy • Transformers",
        "domain": "Natural Language Processing",
        "link": "https://github.com/sitijbiswal-debug"
    },
    {
        "title": "Autonomous Lane Detection",
        "icon": "🚗",
        "description": "A real-time computer vision system for detecting road lanes from video.",
        "tech_stack": "Python • OpenCV • NumPy",
        "domain": "Computer Vision",
        "link": "https://github.com/sitijbiswal-debug"
    }
]

skills = [
    {"name": "Python", "level": 90},
    {"name": "Machine Learning", "level": 80},
    {"name": "Artificial Intelligence", "level": 80},
    {"name": "Computer Vision", "level": 75},
    {"name": "Natural Language Processing", "level": 70},
    {"name": "Flask", "level": 70},
    {"name": "OpenCV", "level": 75},
    {"name": "NumPy", "level": 75},
    {"name": "PyTorch", "level": 65},
    {"name": "Git & GitHub", "level": 65}
]


@app.after_request
def add_security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    return response


@app.route("/")
def home():
    return render_template("index.html", projects=projects, skills=skills)


@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    message = request.form.get("message", "").strip()

    valid_email = re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email)
    if (
        not name or len(name) > 80
        or not valid_email or len(email) > 254
        or not message or len(message) > 2000
    ):
        return render_template(
            "message.html",
            title="Please Check Your Details",
            message="Enter a valid email and keep your name under 80 characters and message under 2,000 characters.",
        ), 400

    # No mail provider or database is configured. Do not log personal form data.
    return render_template(
        "message.html",
        title="Contact Form Demo",
        message="Your details were validated, but this form is not connected to an email service yet. Please contact me through the social links on the portfolio.",
    )


@app.errorhandler(413)
def request_too_large(_error):
    return render_template(
        "message.html",
        title="Message Too Large",
        message="Please keep your message under 2,000 characters.",
    ), 413


if __name__ == "__main__":
    app.run(debug=False)
