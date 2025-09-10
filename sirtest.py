import os

# --- Auto-create requirements.txt ---
requirements = """Flask==3.0.3
gunicorn==23.0.0
"""
with open("requirements.txt", "w") as f:
    f.write(requirements)
# -----------------------------------

from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Moo Beats</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: linear-gradient(to right, #000000, #434343);
                color: white;
                text-align: center;
                height: 100vh;
                margin: 0;
                display: flex;
                justify-content: center;
                align-items: center;
            }
            .box {
                background: rgba(255, 255, 255, 0.1);
                padding: 50px;
                border-radius: 25px;
                display: inline-block;
                box-shadow: 0px 0px 30px rgba(255,255,255,0.5);
            }
            h1 {
                font-size: 70px;  /* Giant title */
                font-weight: bold;
                margin-bottom: 40px;
            }
            p {
                font-size: 40px;  /* Big body text */
                margin-top: 20px;
                line-height: 1.8;
            }
            .signature {
                margin-top: 50px;
                font-style: italic;
                font-size: 36px;  /* Big signature */
                color: #FFD700;
                font-weight: bold;
            }
        </style>
    </head>
    <body>
        <div class="box">
            <h1>Hello Sir 👋</h1>
            <p>I was just testing my skills...<br>
            Wish you all the best...<br>
            Thank you..</p>
            <div class="signature">
                Regards,<br>
                Moo Beats<br>
                Alimoo 🎶
            </div>
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)