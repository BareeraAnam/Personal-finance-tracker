from django.db import models

# Create your models here.
from django.conf import settings


class PredictionHistory(models.Model):

    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)

    description = models.CharField(max_length=255)

    predicted_category = models.CharField(max_length=100)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):

        return self.description