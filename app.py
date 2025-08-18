from flask import Flask, render_template_string

app = Flask(__name__)

# Dummy HTML template with CSS
html_template = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Vijay Kumar - Digital Marketing CEO</title>
    <style>
        body {
            font-family: 'Arial', sans-serif;
            margin: 0;
            padding: 0;
            background: #f4f4f9;
            color: #333;
        }
        header {
            background-color: #007bff;
            color: white;
            padding: 20px 0;
            text-align: center;
        }
        header h1 {
            margin: 0;
            font-size: 2.5em;
        }
        header p {
            margin: 5px 0 0 0;
            font-size: 1.2em;
        }
        section {
            padding: 40px 20px;
            max-width: 900px;
            margin: 0 auto;
        }
        h2 {
            color: #007bff;
            margin-bottom: 10px;
        }
        p {
            line-height: 1.6;
        }
        .skills, .contact {
            margin-top: 30px;
        }
        .skills ul {
            list-style: none;
            padding: 0;
        }
        .skills li {
            background: #007bff;
            color: white;
            display: inline-block;
            padding: 8px 15px;
            margin: 5px;
            border-radius: 5px;
        }
        footer {
            text-align: center;
            padding: 20px 0;
            background: #333;
            color: white;
            margin-top: 40px;
        }
    </style>
</head>
<body>
    <header>
        <h1>Vijay Kumar</h1>
        <p>CEO & Digital Marketing Expert</p>
    </header>
    
    <section>
        <h2>About Me</h2>
        <p>Hello! I'm Vijay Kumar, a passionate digital marketing professional with expertise in SEO, social media strategy, and content creation. I help businesses grow their online presence and drive impactful results.</p>

        <div class="skills">
            <h2>Skills</h2>
            <ul>
                <li>SEO</li>
                <li>Content Marketing</li>
                <li>Social Media</li>
                <li>Analytics</li>
                <li>Brand Strategy</li>
            </ul>
        </div>

        <div class="contact">
            <h2>Contact Me</h2>
            <p>Email: vijay.kumar@example.com</p>
            <p>Phone: +91-9876543210</p>
        </div>
    </section>

    <footer>
        &copy; 2025 Vijay Kumar. All Rights Reserved.
    </footer>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html_template)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
