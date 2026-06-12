from django.contrib import admin

# Register your models here.
from .models import ImportHistory


admin.site.register(
    ImportHistory
)