from django.db import models

# Create your models here.

class Category(models.Model):

    CATEGORY_TYPES = (

        ('income', 'Income'),
        ('expense', 'Expense'),

    )

    name = models.CharField(max_length=100)
    type = models.CharField(max_length=20,choices=CATEGORY_TYPES)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):

        return self.name