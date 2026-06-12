import os
from django.db.models import Window, F, Sum
from django.conf import settings
from transactions.models import Transaction
from .chart_generator import generate_chart
from .pdf_generator import generate_pdf

def create_report(user):
    
    transactions_with_balance = Transaction.objects.filter(user=user).annotate(
        running_balance=Window(
            expression=Sum('amount'),
            order_by=F('date').asc(),
        )
    )

    print("USER:", user)
    print("TRANSACTIONS COUNT:", transactions_with_balance.count())

    chart_path = generate_chart(user)

    report_dir = os.path.join(settings.MEDIA_ROOT, 'reports')
    if not os.path.exists(report_dir):
        os.makedirs(report_dir)

    pdf_path = os.path.join(report_dir, f"report_{user.id}.pdf")

    generate_pdf(pdf_path, transactions_with_balance)

    return f"media/reports/report_{user.id}.pdf"