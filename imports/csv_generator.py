import os
import csv

def generate_csv(path, transactions):

    os.makedirs(os.path.dirname(path), exist_ok=True)

    with open(path, 'w', newline='', encoding='utf-8') as file:

        writer = csv.writer(file)

        writer.writerow([
            'Description',
            'Amount',
            'Category'
        ])

        for transaction in transactions:

            writer.writerow([
                transaction.description,
                transaction.amount,
                transaction.category.name
            ])

    return path