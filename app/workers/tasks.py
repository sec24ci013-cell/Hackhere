from app.workers.celery_app import celery_app
import time

@celery_app.task(name="app.workers.tasks.process_evidence_task")
def process_evidence_task(evidence_id: str):
    """
    Dummy AI processing handoff.
    This simulates Member 2 picking up the piece of evidence, extracting it,
    fetching it from MinIO using the evidence_id, doing OCR, correlation, etc, 
    and writing back AI timeline events to MongoDB.
    """
    print(f"[CELERY] Starting processing pipeline for evidence: {evidence_id}")
    time.sleep(2) # Simulate processing time
    print(f"[CELERY] Processing complete for evidence: {evidence_id}")
    return {"status": "processed", "evidence_id": evidence_id}
