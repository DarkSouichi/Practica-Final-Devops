
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>Mi primera aplicación DevOps</title>
        </head>
        <body style="text-align:center; font-family:Arial; margin-top:100px;">
            <h1>¡Hola Mundo!</h1>
            <p>Mi primera aplicación con CI/CD usando GitHub Actions.</p>
        </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
