from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Python Output in Browser</h1>
    <p>Hello from Flask!</p>
    """

if __name__ == "__main__":
    app.run(debug=True)