from rest_framework import serializers
from .models import PredictionHistory


class PredictionSerializer(serializers.ModelSerializer):

    class Meta:

        model = PredictionHistory

        fields = "__all__"

        read_only_fields = [
            "user",
            "predicted_category"
        ]