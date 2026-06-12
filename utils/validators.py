from django.core.exceptions import (
    ValidationError
)


def validate_amount(value):

    if value <= 0:

        raise ValidationError(

            "Amount must be greater than 0"
        )


def validate_percentage(value):

    if value < 0 or value > 100:

        raise ValidationError(

            "Percentage must be between 0 and 100"
        )