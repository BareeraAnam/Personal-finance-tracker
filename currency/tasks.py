from celery import shared_task


@shared_task
def update_exchange_rates():

    print(
        "Updating exchange rates..."
    )