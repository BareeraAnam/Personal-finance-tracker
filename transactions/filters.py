import django_filters
from .models import Transaction

class TransactionFilter(django_filters.FilterSet):

    start_date = django_filters.DateFilter(field_name='date',lookup_expr='gte')
    end_date = django_filters.DateFilter(field_name='date',lookup_expr='lte')
    category = django_filters.NumberFilter( field_name='category')
    class Meta:
        model = Transaction
        fields = [
            'category',
            'transaction_type'
        ]