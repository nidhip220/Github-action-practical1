# This code is from git https://github.com/nidhip220/Github-action-practical1/edit/main/
from flask import Flask, render_template
app = Flask(__name__)


@app.route('/')
def hello_world():
    return render_template('index.html')


@app.route('/health')
def health():
    return 'Server is up and running'
