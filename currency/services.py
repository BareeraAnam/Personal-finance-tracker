from .models import Currency


def convert_currency(amount,from_currency,to_currency):

    from_obj = Currency.objects.get(code=from_currency)

    to_obj = Currency.objects.get(code=to_currency)

    converted_amount = (amount /from_obj.exchange_rate) * to_obj.exchange_rate

    return round(converted_amount,2)