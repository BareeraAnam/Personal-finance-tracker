from datetime import datetime


def current_month():

    return datetime.now().month


def current_year():

    return datetime.now().year


def calculate_percentage(
        amount,
        total
):

    if total == 0:

        return 0

    return round(
        (amount / total) * 100,
        2
    )


def format_currency(
        amount
):

    return f"Rs {amount}"