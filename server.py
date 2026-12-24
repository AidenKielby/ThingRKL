from flask import Flask, request, render_template
import json
app = Flask(__name__)

all_text = ""

@app.route("/", methods=["POST", "GET"])
def indx():
    return render_template("index.html")

@app.route("/rec", methods=["POST"])
def rec():
    global all_text
    data = request.get_json()
    text = data["text"]
    all_text += text

    return 'good'

@app.route("/for-upd", methods=["GET"])
def for_upd():
    return {
        "text": all_text
    }


app.run(host="0.0.0.0", port=5000)