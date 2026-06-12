from rest_framework import serializers

from .models import (RecurringTransaction)


class RecurringSerializer(serializers.ModelSerializer):

    class Meta:

        model = (
            RecurringTransaction
        )

        fields = "__all__"

        read_only_fields = [
            'user'
        ]