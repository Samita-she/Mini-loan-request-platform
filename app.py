from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flasgger import Swagger
from datetime import datetime
import uuid

app = Flask(__name__)

# ==============================
# CONFIG
# ==============================
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///loans.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)
swagger = Swagger(app)

# ==============================
# MODELS
# ==============================
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone_number = db.Column(db.String(20), nullable=False)

class LoanRequest(db.Model):
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), default="PENDING")  # PENDING, APPROVED, REJECTED
    reason = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# ==============================
# ROUTES
# ==============================

@app.route('/users', methods=['POST'])
def create_user():
    """
    Create a new user
    ---
    tags:
      - Users
    parameters:
      - in: body
        name: body
        schema:
          type: object
          required:
            - name
            - email
            - phone_number
          properties:
            name:
              type: string
              example: John Doe
            email:
              type: string
              example: john@example.com
            phone_number:
              type: string
              example: +254700111222
    responses:
      201:
        description: User created successfully
    """
    data = request.get_json()
    if not data or not data.get("name") or not data.get("email") or not data.get("phone_number"):
        return jsonify({"error": "Missing required fields"}), 400
    
    user = User(name=data['name'], email=data['email'], phone_number=data['phone_number'])
    db.session.add(user)
    db.session.commit()
    return jsonify({"message": "User created", "id": user.id}), 201


@app.route('/loan-requests', methods=['POST'])
def create_loan():
    """
    Create a new loan request
    ---
    tags:
      - Loans
    parameters:
      - in: body
        name: body
        schema:
          type: object
          required:
            - user_id
            - amount
          properties:
            user_id:
              type: integer
              example: 1
            amount:
              type: number
              example: 5000
    responses:
      201:
        description: Loan request created
    """
    data = request.get_json()

    if not data.get("user_id") or not data.get("amount"):
        return jsonify({"error": "Missing required fields"}), 400

    if data["amount"] <= 0 or data["amount"] >= 1000000:
        return jsonify({"error": "Invalid loan amount"}), 400

    # Check if user exists
    user = User.query.get(data["user_id"])
    if not user:
        return jsonify({"error": "User not found"}), 404

    # Prevent duplicate pending requests
    pending = LoanRequest.query.filter_by(user_id=user.id, status="PENDING").first()
    if pending:
        return jsonify({"error": "You already have a pending loan request"}), 400

    loan = LoanRequest(user_id=user.id, amount=data["amount"])
    db.session.add(loan)
    db.session.commit()

    return jsonify({"message": "Loan request created", "loan_id": loan.id}), 201


@app.route('/loan-requests/<loan_id>', methods=['GET'])
def get_loan(loan_id):
    """
    Get loan request details
    ---
    tags:
      - Loans
    parameters:
      - in: path
        name: loan_id
        type: string
        required: true
    responses:
      200:
        description: Loan details
    """
    loan = LoanRequest.query.get(loan_id)
    if not loan:
        return jsonify({"error": "Loan not found"}), 404

    return jsonify({
        "loan_id": loan.id,
        "user_id": loan.user_id,
        "amount": loan.amount,
        "status": loan.status,
        "reason": loan.reason,
        "created_at": loan.created_at,
        "updated_at": loan.updated_at
    })


@app.route('/webhook/credit-score', methods=['POST'])
def webhook_credit_score():
    """
    Webhook to update loan status from credit scoring API
    ---
    tags:
      - Webhook
    parameters:
      - in: body
        name: body
        schema:
          type: object
          required:
            - loan_id
            - status
            - reason
          properties:
            loan_id:
              type: string
              example: "uuid"
            status:
              type: string
              example: APPROVED
            reason:
              type: string
              example: "Good credit history"
    responses:
      200:
        description: Loan updated successfully
    """
    data = request.get_json()

    loan = LoanRequest.query.get(data.get("loan_id"))
    if not loan:
        return jsonify({"error": "Loan not found"}), 404

    loan.status = data.get("status", loan.status)
    loan.reason = data.get("reason", loan.reason)
    db.session.commit()

    return jsonify({"message": "Loan status updated"}), 200

# ==============================
# RUN
# ==============================
if __name__ == '__main__':
    app.run(debug=True)

