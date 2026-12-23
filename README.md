# Banking API Testing using Python

## Project Overview
This project demonstrates REST API testing for a sample Banking Application using **Python, Flask, and the Requests library**.

The application provides banking-related API endpoints such as user login, account balance checking, beneficiary management, fund transfers, and transaction history.

The project focuses on understanding API methods, sending HTTP requests, validating responses, and verifying API functionality.

## Technologies Used
- Python
- Flask
- Requests Library
- REST API
- JSON
- Git and GitHub

## Project Structure

```text
banking_api_testing/
│
├── bankapp.py
├── getbank.py
├── postbank.py
├── putbank.py
├── deletebank.py
└── README.md
```

## API Endpoints Tested

| HTTP Method | Endpoint | Description |
|---|---|---|
| POST | `/api/login` | User login |
| GET | `/api/accounts/<account_id>/balance` | Retrieve account balance |
| POST | `/api/beneficiaries` | Add a beneficiary |
| GET | `/api/beneficiaries` | Retrieve beneficiaries |
| PUT | `/api/beneficiaries/<beneficiary_id>` | Update beneficiary details |
| POST | `/api/transfers` | Perform fund transfer |
| GET | `/api/transactions` | Retrieve transaction history |
| DELETE | `/api/beneficiaries/<beneficiary_id>` | Delete a beneficiary |

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/SANTHIYA1304/banking_api_testing.git
```

### 2. Navigate to the Project Folder

```bash
cd banking_api_testing
```

### 3. Install Required Libraries

```bash
pip install flask requests
```

### 4. Start the Flask Application

```bash
python bankapp.py
```

The server will run at:

`http://127.0.0.1:5001`

### 5. Execute API Test Scripts

Open another terminal and execute the test scripts individually:

```bash
python getbank.py
python postbank.py
python putbank.py
python deletebank.py
```

## Testing Concepts Covered

- HTTP methods: GET, POST, PUT, DELETE
- API request and response handling
- HTTP status code validation
- JSON request payloads
- Response body validation
- Creating, retrieving, updating, and deleting resources
- Basic positive API testing

## Key Learning Outcomes

- Understanding REST API architecture.
- Sending API requests using Python Requests.
- Testing API endpoints using different HTTP methods.
- Validating API responses and status codes.
- Understanding CRUD operations.
- Working with Flask to create a sample REST API.

## Note

This is a learning project built with sample banking data. It uses in-memory storage and is not intended for real banking transactions or production use.

## Author

**Santhiya**

Computer Science and Engineering
