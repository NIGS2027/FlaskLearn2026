# Importing Flask Class
from flask import Flask

# Create Flask Object
app = Flask(__name__)


# Create Route
@app.route('/')
def HomePage():
    return "This is Commented Steps"


# Run Flask Application
if __name__ == "__main__":
    app.run(debug=True)
