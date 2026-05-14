from fastapi_mail import FastMail, MessageSchema

from app.utils.email_config import conf


def send_order_email(
    email: str,
    name: str,
    order_id: int,
    total_amount: float
):

    print("\n========== ORDER EMAIL ==========")

    print(f"To: {email}")

    print(f"Hello {name},")

    print(
        f"Your order #{order_id} "
        f"has been placed successfully."
    )

    print(f"Total: ₹{total_amount}")

    print("=================================\n")