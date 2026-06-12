from django.db import models

# Create your models here.
from django.conf import settings


class ImportHistory(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    file = models.FileField(upload_to='csv_uploads/')
    imported_records = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):

        return f"{self.user.username}"

        