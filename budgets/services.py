from transactions.models import Transaction
from django.db.models import Sum


def calculate_budget_spending(
        user,
        category,
        month,
        year
):

    total = Transaction.objects.filter(
        user=user,
        category=category,
        date__month=month,
        date__year=year,
        transaction_type='expense'
    ).aggregate(
        total=Sum('amount')
    )

    return total["total"] or 0