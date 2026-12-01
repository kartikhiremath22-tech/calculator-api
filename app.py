from flask import Flask, request, jsonify

app = Flask(__name__)

OPERATIONS = {
    "add":      lambda a, b: a + b,
    "subtract": lambda a, b: a - b,
    "multiply": lambda a, b: a * b,
    "divide":   lambda a, b: a / b,
}

@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.get_json(silent=True)

    if not data:
        return jsonify(error="Request body must be JSON"), 400

    a = data.get("a")
    b = data.get("b")
    op = data.get("operation")

    if op not in OPERATIONS:
        return jsonify(error=f"operation must be one of {list(OPERATIONS)}"), 400

    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        return jsonify(error="a and b must be numbers"), 400

    if op == "divide" and b == 0:
        return jsonify(error="Cannot divide by zero"), 400

    result = OPERATIONS[op](a, b)
    return jsonify(a=a, b=b, operation=op, result=result)

if __name__ == "__main__":
    app.run(debug=True, port=5000)