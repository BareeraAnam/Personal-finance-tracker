from django.db import models

# Create your models here.
from django.conf import settings
from categories.models import Category


class RecurringTransaction(models.Model):

    REPEAT_CHOICES = (

        ('daily', 'Daily'),
        ('weekly', 'Weekly'),
        ('monthly', 'Monthly')

    )

    TRANSACTION_TYPES = (

        ('income', 'Income'),
        ('expense', 'Expense')
    )

    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)

    title = models.CharField(max_length=100)

    amount = models.DecimalField(max_digits=10,decimal_places=2)

    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    transaction_type = models.CharField(max_length=20,choices=TRANSACTION_TYPES)

    frequency = models.CharField(max_length=20,choices=REPEAT_CHOICES)

    start_date = models.DateField()

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):

        return self.title