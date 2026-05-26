from flask import Flask, render_template, redirect, request
import subprocess
import pandas as pd
import os
import sys

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        user_name = request.form["user_name"]

        subprocess.Popen(
            [sys.executable, "modules/collect_faces.py", user_name],
            shell=True
        )

        return render_template(
            "message.html",
            title="Face Registration Started",
            message="Webcam will open now. Please keep your face visible until 50 images are captured. After capture is complete, click Train Model."
        )

    return render_template("register.html")


@app.route("/train")
def train():

    subprocess.Popen(
        [sys.executable, "modules/train_model.py"],
        shell=True
    )

    return render_template(
        "message.html",
        title="Model Training Started",
        message="Training is running. After a few seconds, go back home and click Start Recognition."
    )


@app.route("/start")
def start():

    subprocess.Popen(
        [sys.executable, "modules/recognize_face.py"],
        shell=True
    )

    return render_template(
        "message.html",
        title="Recognition Started",
        message="Face recognition window will open now. Press Q on the camera window to stop recognition."
    )


@app.route("/logs")
def logs():

    log_file = "logs/access_logs.csv"

    if os.path.exists(log_file):

        data = pd.read_csv(log_file)

        tables = data.to_html(classes="table", index=False)

        return render_template("logs.html", tables=tables)

    return "No Logs Found"


if __name__ == "__main__":
    app.run(debug=True)