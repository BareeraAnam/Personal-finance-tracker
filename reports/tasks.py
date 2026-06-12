from celery import shared_task
from .services import create_report


@shared_task
def generate_report_task(
        user_id
):

    from accounts.models import User

    user = User.objects.get(
        id=user_id
    )

    create_report(
        user
    )

    return "Report Generated"