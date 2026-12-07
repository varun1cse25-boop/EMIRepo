from flask import Flask

@app.route("/")
def home():
return "EMIApp"
@app.route("/health")
def health():
    