from django.db import models

# Create your models here.
from django.conf import settings
from categories.models import Category
from currency.models import Currency


class Transaction(models.Model):

    TRANSACTION_TYPES = (

        ('income', 'Income'),
        ('expense', 'Expense')

    )

    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    category = models.ForeignKey(Category,on_delete=models.CASCADE)
    currency = models.ForeignKey(Currency,on_delete=models.CASCADE)
    transaction_type = models.CharField( max_length=20,choices=TRANSACTION_TYPES)
    amount = models.DecimalField( max_digits=10,decimal_places=2)
    description = models.TextField()
    date = models.DateField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):

        return f"{self.user.username}"