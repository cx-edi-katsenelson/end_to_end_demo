"""Demo REST service. INTENTIONALLY VULNERABLE - for security scanning demos only."""
import ast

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
    expression = payload["expression"]
    if not isinstance(expression, str):
        return jsonify(error="'expression' must be a string"), 400
    try:
        # Only Python literals are accepted; arbitrary code is never executed.
        result = ast.literal_eval(expression)
    except (ValueError, SyntaxError, TypeError, MemoryError, RecursionError):
        return jsonify(error="'expression' must be a valid Python literal"), 400
    return jsonify(result=str(result)), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
