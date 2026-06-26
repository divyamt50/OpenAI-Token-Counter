# Token Counter API

A simple FastAPI application that uses OpenAI's `tiktoken` library to tokenize text and expose APIs for:

- Getting the total number of tokens in a string.
- Viewing each individual token along with its decoded value.

## Features

- Health check endpoint
- Count tokens for any input string
- Decode and inspect each token
- Uses the `gpt-4.1-mini` tokenizer

---

## Project Structure

```
.
├── main.py          # FastAPI application
├── schema.py        # Pydantic request schema
├── pyproject.toml   # Project dependencies
├── uv.lock
└── README.md
```

---

## Installation

### Clone the repository

```bash
git clone <your-repository-url>
cd <repository-name>
```

### Install dependencies

Using uv:

```bash
uv sync
```

Or using pip:

```bash
pip install fastapi uvicorn tiktoken requests
```

---

## Running the API

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

The server will start at:

```
http://127.0.0.1:8000
```

Interactive API documentation:

```
http://127.0.0.1:8000/docs
```

Alternative documentation:

```
http://127.0.0.1:8000/redoc
```

---

# API Endpoints

## Health Check

### GET /

Returns the API status.

### Response

```json
{
  "health check": "passed"
}
```

---

## Get Total Token Count

### POST /api/get_token_count

### Request Body

```json
{
  "input_string": "Hello, world!"
}
```

### Response

```json
{
  "total token count": [9906, 11, 1917, 0]
}
```

> **Note:** The current implementation returns the list of token IDs rather than the numeric count. To return the count instead, replace:

```python
return {"total token count": tokens}
```

with

```python
return {"total token count": len(tokens)}
```

---

## Get Individual Tokens

### POST /api/get_individual_token_count

### Request Body

```json
{
  "input_string": "Hello, world!"
}
```

### Response

```json
[
  {
    "9906": "Hello"
  },
  {
    "11": ","
  },
  {
    "1917": " world"
  },
  {
    "0": "!"
  }
]
```

Each object contains:

- Token ID
- Decoded token text

---

## Technology Stack

- Python
- FastAPI
- Pydantic
- tiktoken
- Uvicorn

---

## Example cURL

### Get token IDs

```bash
curl -X POST "http://127.0.0.1:8000/api/get_token_count" \
-H "Content-Type: application/json" \
-d '{"input_string":"OpenAI builds amazing models"}'
```

### Get individual tokens

```bash
curl -X POST "http://127.0.0.1:8000/api/get_individual_token_count" \
-H "Content-Type: application/json" \
-d '{"input_string":"OpenAI builds amazing models"}'
```

---

## Future Improvements

- Return actual token count instead of token IDs
- Support multiple tokenizer models
- Batch tokenization
- Token cost estimation
- Encode and decode endpoints
- Response metadata (model, token count, encoding)
