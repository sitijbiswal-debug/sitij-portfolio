from flask import Flask, render_template, request

app = Flask(__name__)

projects = [
    {
        "title": "Chest X-Ray Classifier",
        "icon": "🩻",
        "description": "A CNN-based system for detecting pneumonia from chest X-ray images.",
        "tech_stack": "Python • PyTorch • OpenCV • Flask",
        "domain": "Computer Vision",
        "link": "https://github.com/YOUR_USERNAME/chest-xray-ml"
    },
    {
        "title": "Resume Parsing Chatbot",
        "icon": "🤖",
        "description": "An NLP application that extracts important skills and experience from resumes.",
        "tech_stack": "Python • spaCy • Transformers",
        "domain": "Natural Language Processing",
        "link": "https://github.com/YOUR_USERNAME/resume-chatbot"
    },
    {
        "title": "Autonomous Lane Detection",
        "icon": "🚗",
        "description": "A real-time computer vision system for detecting road lanes from video.",
        "tech_stack": "Python • OpenCV • NumPy",
        "domain": "Computer Vision",
        "link": "https://github.com/YOUR_USERNAME/lane-detection"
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

@app.route("/")
def home():
    return render_template("index.html", projects=projects, skills=skills)

@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    message = request.form.get("message", "").strip()

    if not name or not email or not message:
        return render_template("message.html",
                               title="Missing Information",
                               message="Please fill in all the fields.")

    print(f"CONTACT | {name} | {email} | {message}")

    return render_template("message.html",
                           title="Message Received 🚀",
                           message="Thank you for contacting me. I'll get back to you soon!")

if __name__ == "__main__":
    app.run(debug=True)
