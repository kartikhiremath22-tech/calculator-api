# 🧮 Calculator API

A simple REST API for basic arithmetic, built with **Python + Flask**.

## ✨ Features

- ➕ Add, ➖ Subtract, ✖️ Multiply, ➗ Divide
- ✅ Input validation
- 🚫 Division-by-zero protection
- 📦 JSON in / JSON out
- 🎯 Proper HTTP status codes

## 🚀 Run Locally

```bash
# Clone the repo
git clone https://github.com/kartikhiremath22-tech/calculator-api.git
cd calculator-api

# Set up virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Run the server
python app.py
```

Server starts at `http://localhost:5000`.

## 📡 API Endpoint

### `POST /calculate`

**Request body:**

```json
{
  "a": 10,
  "b": 5,
  "operation": "add"
}
```

**Supported operations:** `add`, `subtract`, `multiply`, `divide`

**Response:**

```json
{
  "a": 10,
  "b": 5,
  "operation": "add",
  "result": 15
}
```

**Error responses (HTTP 400):**

```json
{ "error": "Cannot divide by zero" }
{ "error": "a and b must be numbers" }
{ "error": "operation must be one of ['add', 'subtract', 'multiply', 'divide']" }
```

## 🧪 Example (curl)

```bash
curl -X POST http://localhost:5000/calculate \
  -H "Content-Type: application/json" \
  -d '{"a": 10, "b": 5, "operation": "multiply"}'
```

## 🛠 Tech Stack

- Python 3.14
- Flask

## 📄 License

MIT