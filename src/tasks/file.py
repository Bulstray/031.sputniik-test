from core.celery_broker import celery_app, run_in_worker_loop


@celery_app.task
def scan_file_for_threats(file_id: str) -> None:
    from service.file import _scan_file_for_threats

    run_in_worker_loop(_scan_file_for_threats(file_id))


@celery_app.task
def extract_file_metadata(file_id: str) -> None:
    from service.file import _extract_file_metadata

    run_in_worker_loop(_extract_file_metadata(file_id))
