#[![Auto Linter](https://github.com/nidhip220/Github-action-practical1/actions/workflows/linter.yml/badge.svg)](https://github.com/nidhip220/Github-action-practical1/actions/workflows/linter.yml)# Flask App
from flask import Flask, render_template
app = Flask(__name__)


@app.route('/')
def hello_world():
    return render_template('index.html')


@app.route('/health')
def health():
    return 'Server is up and running'
