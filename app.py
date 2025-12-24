from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/leo")
def leo():
    return render_template("leo.html")

@app.route("/recuerdos")
def recuerdos():
    return render_template("recuerdos.html")

@app.route("/navidad")
def navidad():
    return render_template("navidad.html")

if __name__ == "__main__":
    app.run(debug=True)
