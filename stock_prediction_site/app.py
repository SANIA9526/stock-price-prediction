from flask import Flask, render_template, request
from model import predict_price

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():

    prediction = None

    if request.method == "POST":
        stock = request.form["stock"]
        prediction = predict_price(stock)

    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)