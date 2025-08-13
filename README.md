# Mini Loan Request Platform

A simple backend service for managing **loan requests** and **user accounts**, built with **Flask**, **SQLAlchemy**, and **Swagger** documentation.  
It supports creating users, submitting loan requests, checking loan statuses, and receiving credit score updates via webhook — all testable directly in **Swagger UI**.

# Features

- **User Management** – Create new users with name, email, and phone number.
- **Loan Requests** – Submit a loan request for a registered user.
- **Loan Status** – Retrieve the status of a specific loan request.
- **Credit Scoring Webhook** – Receive status updates from external credit scoring services.
- **API Documentation & Testing** – Interactive Swagger UI for testing all endpoints.

## 🛠 Tech Stack

- **Backend Framework:** Flask
- **Database ORM:** Flask-SQLAlchemy
- **Migrations:** Flask-Migrate
- **Documentation:** Flasgger (Swagger UI)
- **Environment Management:** Python-dotenv

## Project Structure

Mini-loan-request-platform/
│-- app.py # Main Flask app with routes & Swagger docs
│-- requirements.txt # Python dependencies
│-- migrations/ # Database migration files
│-- README.md # Project documentation

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

git clone https://github.com/samita-she/mini-loan-request-platform.git
cd mini-loan-request-platform
2️⃣ Create a Virtual Environment
python -m venv venv
Activate it:
Windows (PowerShell):
venv\Scripts\activate
Mac/Linux:
source venv/bin/activate
3️⃣ Install Dependencies
pip install -r requirements.txt
4️⃣ Set Up Environment Variables
Create a .env file in the root folder:
FLASK_APP=app.py
FLASK_ENV=development
SQLALCHEMY_DATABASE_URI=sqlite:///loan_platform.db
5️⃣ Initialize Database
flask db init # Only run the first time (skip if migrations folder exists)
flask db migrate -m "Initial migration"
flask db upgrade
6️⃣ Run the Server
flask run
Server will start at:
http://127.0.0.1:8000
📖 API Documentation & Testing in Swagger
Once the server is running, open:

http://127.0.0.1:8000/apidocs
From the Swagger UI, you can:

Create a User – Fill in name, email, and phone_number → Execute.

Submit a Loan Request – Enter user_id and amount → Execute.

Check Loan Status – Enter loan_id → Execute.

Simulate Credit Score Update – Use /webhook/credit-score endpoint → Execute.

📌 Example Request: Create User
{
"name": "John Doe",
"email": "john@example.com",
"phone_number": "+254700111222"
}
🛡 License
This project is licensed under the MIT License.

👨‍💻 Author
Samita Sheila
