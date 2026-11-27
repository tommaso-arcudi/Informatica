from flask import Flask, render_template
app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/CaricaFoto")
def CaricaFoto():
    return render_template("CaricaFoto.html")

@app.route("/LeMieCartelle ")
def LeMieCartelle():
    return render_template("LeMieCartelle.html")

@app.route("/TrovaAmico")
def TrovaAmico():
    return render_template("TrovaAmico.html")

@app.route("/CercaFoto")
def CercaFoto():
    return render_template("CercaFoto.html")

if __name__ == "__main__":
    app.run(debug=True)