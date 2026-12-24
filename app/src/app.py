import os
from flask import Flask, jsonify

app = Flask(__name__)
APP_VERSION = os.getenv("APP_VERSION", "v1.0")

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "LOS-API",
        "version": APP_VERSION
    }), 200

@app.route("/loan-check")
def loan_check():
    return jsonify({
        "product": "Loan Origination System",
        "version": APP_VERSION,
        "kyc_status": "VERIFIED",
        "eligibility": "APPROVED",
        "max_limit_inr": 500000
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
