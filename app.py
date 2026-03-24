from flask import Flask, request, jsonify
from flask_cors import CORS
app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})
@app.route("/")
def home():
    return "Server is Running!"
@app.route("/submit", methods=["POST"])
def submit():
    data = request.get_json()
    print("Received data:", data)
    return jsonify({
        "message": "Data received successfully",
        "received_data": data
    })
if __name__ == "__main__":
     app.run(debug=True)
    