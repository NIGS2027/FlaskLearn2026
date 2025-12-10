# Import Module form Flask
from flask import Flask

app = Flask(__name__)


@app.route('/')
def home():
    return "This is Home Page"


@app.route('/about')
def about():
    return "This is About us Page"


if __name__ == '__main__':
    app.run(host='192.168.1.7', port=5001, debug=True)
