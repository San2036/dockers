# app.py
from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "<h2>Hello, Sundesh! 🚀<br>This is your Docker web app running.</h2>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)