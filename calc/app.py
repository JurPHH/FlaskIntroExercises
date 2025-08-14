# Put your app in here.
from flask import Flask, request
from operations import add, sub, mult, div

app = Flask(__name__)

@app.route("/add", methods=["POST"])
def add_numbers():
    data = request.json
    result = add(data["a"], data["b"])
    return {"result": result}

@app.route("/sub", methods=["POST"])
def sub_numbers():
    data = request.json
    result = sub(data["a"], data["b"])
    return {"result": result}

@app.route("/mult", methods=["POST"])
def mult_numbers():
    data = request.json
    result = mult(data["a"], data["b"])
    return {"result": result}

@app.route("/div", methods=["POST"])
def div_numbers():
    data = request.json
    result = div(data["a"], data["b"])
    return {"result": result}

