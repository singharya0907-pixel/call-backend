from flask import Flask, request, jsonify
from twilio.rest import Client
from flask_cors import CORS
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Twilio credentials from environment variables
account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")
twilio_number = os.getenv("TWILIO_NUMBER")

client = Client(account_sid, auth_token)

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Enable CORS for frontend requests

@app.route('/')
def home():
    return "Server is running!"

@app.route("/make-call", methods=["POST"])
def make_call():
    data = request.get_json()
    user_number = data.get("number")

    if not user_number:
        return jsonify({"message": "No number provided"}), 400

    try:
        call = client.calls.create(
            to=user_number,
            from_=twilio_number,
            url="http://demo.twilio.com/docs/voice.xml"
        )
        return jsonify({"message": "Call triggered successfully!"})

    except Exception as e:
        return jsonify({"message": f"Error: {str(e)}"}), 400

if __name__ == "__main__":
    # Use host 0.0.0.0 for deployment on Railway/other cloud platforms
    app.run(host="0.0.0.0", port=5000)