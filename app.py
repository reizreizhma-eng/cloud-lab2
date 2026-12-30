import os,socket,datetime
from flask import Flask,jsonify

app=Flask(__name__)

@app.route("/")
def home():
    name=os.environ.get("STUDENT_NAME","Unknown student")
    return f"<h1>Cloud Lab 2 (v2) - {name}</h1><p>Served by PaaS host: {socket.gethostname()}</p>"

@app.route("/health")
def health():
    return jsonify(status="ok",time=datetime.datetime.utcnow().isoformat())
