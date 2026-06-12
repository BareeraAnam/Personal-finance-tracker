from .csv_parser import parse_csv
from transactions.models import Transaction
from categories.models import Category


def import_transactions(user, file):

    dataframe = parse_csv(file)

    if dataframe is None or dataframe.empty:
        return 0

    count = 0

    # safer category handling
    category = Category.objects.first()

    if not category:
        raise Exception("No category found in database")

    for _, row in dataframe.iterrows():

        Transaction.objects.create(
            user=user,
            amount=abs(float(row.get('Amount', 0))),
            description=row.get('Description', ''),
            category=category,
            transaction_type='expense'
        )

        count += 1

    return count