from celery import shared_task
from .models import Budget
from .services import calculate_budget_spending


@shared_task
def check_budget_limits():

    budgets = Budget.objects.all()

    for budget in budgets:

        spent = calculate_budget_spending(
            budget.user,
            budget.category,
            budget.month,
            budget.year
        )

        if spent > budget.amount_limit:

            print(
                f"{budget.user} exceeded budget"
            )