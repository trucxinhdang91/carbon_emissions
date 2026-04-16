from fastapi import FastAPI

from app.api.routes_intake import router as intake_router
from app.api.routes_jobs import router as jobs_router
from app.api.routes_knowledge import router as knowledge_router
from app.api.routes_review import router as review_router

app = FastAPI(title="American Eye Center - AI Marketing Agents")
app.include_router(intake_router)
app.include_router(jobs_router)
app.include_router(knowledge_router)
app.include_router(review_router)


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}
