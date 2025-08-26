from flask import Flask
import subprocess

app = Flask(__name__)

@app.route('/')
def index():
    return 'Index Page'

@app.route('/print')
def print():
    lpr = subprocess.Popen(["lpr"], stdin=subprocess.PIPE)
    lpr.stdin.write(b"Testing\n")
    lpr.stdin.close()
    lpr.wait()
    return "Print job sent!"