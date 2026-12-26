from flask import Flask
from flask_cors import CORS
app = Flask(name)
CORS(app)
@app.route("/") 
def home():
return "Middleware is active"
if name == "main":
app.run(host="0.0.0.0", port=5000)
