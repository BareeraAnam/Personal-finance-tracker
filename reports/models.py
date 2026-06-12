from django.db import models

# Create your models here.
from django.conf import settings


class FinancialReport(models.Model):

    REPORT_TYPES = (

        ('monthly','Monthly'),
        ('yearly','Yearly')
    )

    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    report_type = models.CharField(max_length=20,choices=REPORT_TYPES)
    pdf_file = models.FileField(upload_to='reports/',blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):

        return f"{self.user.username}"