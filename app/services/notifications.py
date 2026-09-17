"""Notification stubs - in production these would send emails/SMS/webhooks."""


def send_email(to_user_id: str, subject: str, body: str) -> None:
    print(f"[email] to={to_user_id} subject={subject!r}")


def notify_payment_success(order_id: str, amount: float) -> None:
    print(f"[notify] payment succeeded for order={order_id} amount={amount}")


def notify_refund_issued(order_id: str, amount: float) -> None:
    print(f"[notify] refund issued for order={order_id} amount={amount}")
