from core.celery_broker import celery_app, run_in_worker_loop


@celery_app.task
def send_file_alert(file_id: str) -> None:
    from service.alert_service import _send_file_alert

    run_in_worker_loop(_send_file_alert(file_id))
