from firebase_functions import firestore_fn, options
from firebase_admin import initialize_app, firestore
import time
import random

initialize_app()

MOCK_IMAGES = [
    "https://img.freepik.com/free-vector/colorful-bird-illustration-gradient_343694-1741.jpg?t=st=1764888226~exp=1764891826~hmac=644ae1449a6bfaf100d43707863e7875434228246597c0761eb5c62122a5f4e1&w=1480",
    "https://img.freepik.com/free-vector/colorful-bird-illustration-gradient_343694-1741.jpg?t=st=1764888226~exp=1764891826~hmac=644ae1449a6bfaf100d43707863e7875434228246597c0761eb5c62122a5f4e1&w=1480",
    "https://img.freepik.com/free-vector/colorful-bird-illustration-gradient_343694-1741.jpg?t=st=1764888226~exp=1764891826~hmac=644ae1449a6bfaf100d43707863e7875434228246597c0761eb5c62122a5f4e1&w=1480",
]

@firestore_fn.on_document_created(document="jobs/{jobId}")
def generate_ai_art(event: firestore_fn.Event[firestore_fn.DocumentSnapshot]) -> None:
    doc_ref = event.data.reference
    job_id = event.params["jobId"]
    
    delay_seconds = random.randint(30, 60)
    time.sleep(delay_seconds)

    if random.random() < 0.10:
        doc_ref.update({
            "status": "failed",
            "error": "AI servisi yanıt vermiyor.",
            "completedAt": firestore.SERVER_TIMESTAMP
        })
        return

    result_image = random.choice(MOCK_IMAGES)
    
    doc_ref.update({
        "status": "done",
        "resultUrl": result_image,
        "completedAt": firestore.SERVER_TIMESTAMP
    })