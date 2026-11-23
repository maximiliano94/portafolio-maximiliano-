from flask import Flask,render_template
from livereload import Server



app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/sobre-mi")
def sobre_mi():
    return render_template("sobre_mi.html")

if __name__ == "__main__":
    app.run(debug=True, port=5001)


if __name__ == "__main__":
    server = Server(app.wsgi_app)
    server.watch("templates/**/*.html")
    server.watch("static/**/*.css")
    server.watch("app.py")
    server.serve(port=5001, debug=True)