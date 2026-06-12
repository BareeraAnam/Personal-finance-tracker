from celery import shared_task


@shared_task
def retrain_model():

    print(
        "Retraining model..."
    )