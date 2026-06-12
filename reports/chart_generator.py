import os
import matplotlib
matplotlib.use('Agg')  
import matplotlib.pyplot as plt
from django.db.models import Sum
from django.conf import settings
from transactions.models import Transaction

def generate_chart(user):
    expenses = Transaction.objects.filter(
        user=user,
        transaction_type='expense'
    )

    data = expenses.values('category__name').annotate(total=Sum('amount'))
    categories = [item['category__name'] for item in data]
    amounts = [float(item['total']) for item in data]

    if not amounts:
        return None

    fig, ax = plt.subplots(figsize=(6, 6))
    
    ax.pie(amounts, labels=categories, autopct='%1.1f%%', startangle=140)
    ax.set_title("Expense Breakdown by Category")

    chart_dir = os.path.join(settings.MEDIA_ROOT, 'charts')
    if not os.path.exists(chart_dir):
        os.makedirs(chart_dir)

    file_name = f"chart_{user.id}.png"
    full_path = os.path.join(chart_dir, file_name)
    plt.savefig(full_path, bbox_inches='tight')
    plt.close(fig) 
    return f"media/charts/{file_name}"