from celery import shared_task

from .email_service import (
    send_notification_email
)


@shared_task
def send_budget_alert_email(
        email,
        amount
):

    subject = "Budget Alert"

    message = f"""
    You exceeded your budget.

    Amount: {amount}
    """

    send_notification_email(

        subject,

        message,

        email
    )