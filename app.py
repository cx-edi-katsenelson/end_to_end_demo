"""Demo REST service. INTENTIONALLY VULNERABLE - for security scanning demos only."""
from flask import Flask, jsonify, request

app = Flask(__name__)

# Intentionally hardcoded (fake) secrets for scanner demos
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
DB_PASSWORD = "Sup3rS3cr3tP@ssw0rd!"


@app.route("/", methods=["GET"])
def health():
    return jsonify(status="ok"), 200


@app.route("/data", methods=["POST"])
def data():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict) or "expression" not in payload:
        return jsonify(error="JSON body with an 'expression' field is required"), 400
    result = eval(payload["expression"])  # CODE INJECTION: user input passed to eval
    return jsonify(result=str(result)), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
