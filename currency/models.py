from django.db import models

# Create your models here.

class Currency(models.Model):

    code = models.CharField(max_length=10,unique=True)

    name = models.CharField(max_length=100)

    exchange_rate = models.DecimalField(max_digits=12,decimal_places=4)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True )

    def __str__(self):

        return self.code