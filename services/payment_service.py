import requests

from flask import current_app

from database.db import db
from models.payment import Payment
from models.transaction import Transaction


def create_payment(data: dict) -> dict:
    payment = Payment(
        user_id=data["user_id"],
        amount=float(data["amount"]),
        currency=data.get("currency", "USD"),
        status="pending",
    )

    db.session.add(payment)
    db.session.commit()

    return payment.to_dict()


def process_payment(payment_id: int) -> dict:
    payment = Payment.query.get(payment_id)
    if not payment:
        return {"error": "payment not found"}, 404

    # Simulate processing
    payment.status = "completed"
    db.session.commit()

    # Update balance service
    balance_response = _update_balance(payment.user_id, payment.amount)

    # Log transaction to transaction service
    transaction_response = _log_transaction(payment)

    # Notify user
    notification_response = _notify_user(
        user_id=payment.user_id,
        event="payment_success",
        payload={
            "payment_id": payment.id,
            "amount": payment.amount,
            "currency": payment.currency,
        },
    )

    return {
        "payment": payment.to_dict(),
        "balance_update": balance_response,
        "transaction_log": transaction_response,
        "notification": notification_response,
    }


def _update_balance(user_id: str, amount: float) -> dict:
    url = f"{current_app.config['BALANCE_SERVICE_URL']}/balance/update"
    payload = {"user_id": user_id, "amount": amount}
    try:
        resp = requests.post(url, json=payload, timeout=5)
        return resp.json()
    except Exception as e:
        return {"error": "balance service unavailable", "details": str(e)}


def _log_transaction(payment: Payment) -> dict:
    url = f"{current_app.config['TRANSACTION_SERVICE_URL']}/transactions"
    payload = {
        "payment_id": payment.id,
        "user_id": payment.user_id,
        "type": "payment",
        "amount": payment.amount,
        "status": payment.status,
    }
    try:
        resp = requests.post(url, json=payload, timeout=5)
        return resp.json()
    except Exception as e:
        return {"error": "transaction service unavailable", "details": str(e)}


def _notify_user(user_id: str, event: str, payload: dict) -> dict:
    url = f"{current_app.config['NOTIFICATION_SERVICE_URL']}/notifications/send"
    data = {"user_id": user_id, "event": event, "payload": payload}
    try:
        resp = requests.post(url, json=data, timeout=5)
        return resp.json()
    except Exception as e:
        return {"error": "notification service unavailable", "details": str(e)}
