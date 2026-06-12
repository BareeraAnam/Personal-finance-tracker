from django.urls import path

from .views import (
    ImportCSVView,DownloadCSVView
)
urlpatterns = [
    path('csv/', ImportCSVView.as_view(), name='csv-import'),
    path('download/', DownloadCSVView.as_view(), name='csv-download'),
]