from rest_framework.permissions import (
    IsAuthenticated
)


class PredictionPermission(
    IsAuthenticated
):

    pass