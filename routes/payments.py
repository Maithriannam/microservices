from flask import Blueprint, jsonify, request

from models.payment import Payment
from models.transaction import Transaction
from database.db import db
from services.payment_service import create_payment, process_payment

payments_bp = Blueprint("payments", __name__, url_prefix="/payments")


@payments_bp.route("/create", methods=["POST"])
def create():
    data = request.get_json(force=True)
    if not data or "user_id" not in data or "amount" not in data:
        return jsonify({"error": "user_id and amount are required"}), 400

    payment = create_payment(data)
    return jsonify({"payment": payment}), 201


@payments_bp.route("/process", methods=["POST"])
def process():
    data = request.get_json(force=True)
    if not data or "payment_id" not in data:
        return jsonify({"error": "payment_id is required"}), 400

    result = process_payment(data["payment_id"])
    return jsonify(result), 200


@payments_bp.route("/history", methods=["GET"])
def history():
    payments = Payment.query.order_by(Payment.created_at.desc()).all()
    return jsonify({"payments": [p.to_dict() for p in payments]})


@payments_bp.route("/<int:payment_id>", methods=["GET"])
def get_payment(payment_id: int):
    payment = Payment.query.get(payment_id)
    if not payment:
        return jsonify({"error": "not found"}), 404

    return jsonify({"payment": payment.to_dict()})
