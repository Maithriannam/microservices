# Payment Service

Flask microservice responsible for creating and processing payments.

## Responsibilities

- Create payment intent
- Process payments
- Store transaction records
- Notify Notification Service on success
- Update Balance Service on success

## Run

1. Create a virtual environment and install dependencies:

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -r requirements.txt
```

2. Copy `.env.example` to `.env` and adjust values.

3. Run the service:

```bash
python app.py
```

## API

- `POST /payments/create` - create payment record
- `POST /payments/process` - process payment (simulate success)
- `GET /payments/history` - list payments
- `GET /payments/<id>` - get payment by ID

## Notes

This service calls:
- Balance Service (`BALANCE_SERVICE_URL`)
- Transaction Service (`TRANSACTION_SERVICE_URL`)
- Notification Service (`NOTIFICATION_SERVICE_URL`)
