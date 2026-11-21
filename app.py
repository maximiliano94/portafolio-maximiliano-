from flask import Flask,render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/sobre-mi")
def sobre_mi():
    return "Estoy aprendiendo Python y Flask"

if __name__ == "__main__":
    app.run(debug=True, port=5001)

