from datetime import datetime

from database.db import db


class Transaction(db.Model):
    __tablename__ = "transactions"

    id = db.Column(db.Integer, primary_key=True)
    payment_id = db.Column(db.Integer, nullable=False)
    user_id = db.Column(db.String(64), nullable=False)
    type = db.Column(db.String(32), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(32), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "payment_id": self.payment_id,
            "user_id": self.user_id,
            "type": self.type,
            "amount": self.amount,
            "status": self.status,
            "created_at": self.created_at.isoformat(),
        }
