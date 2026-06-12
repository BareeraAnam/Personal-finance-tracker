from celery import shared_task
from datetime import date
from .models import (RecurringTransaction)
from transactions.models import (Transaction)


@shared_task
def create_recurring_transactions():

    today = date.today()

    recurring_transactions = (

        RecurringTransaction.objects.filter(
            is_active=True
        )
    )

    for item in recurring_transactions:

        Transaction.objects.create(

            user=item.user,

            amount=item.amount,

            category=item.category,

            transaction_type=item.transaction_type,

            description=item.title
        )

    return "Recurring transactions created"