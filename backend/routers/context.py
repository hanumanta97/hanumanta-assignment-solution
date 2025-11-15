from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
import retrieval, ranking, compaction, models, schemas
from models import ContextPackage, ContextAction, FailureLog

router = APIRouter(prefix="/api", tags=["context"])

# Dependency: get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Query endpoint
@router.get("/query", response_model=schemas.ContextResponse)
def query_context(query: str, user_id: str = "guest", db: Session = Depends(get_db)):
    if not query:
        raise HTTPException(status_code=400, detail="query param required")

    # -------------------------
    # Step 1: Retrieval
    # -------------------------
    candidates = retrieval.get_candidates(db, query, user_id)
    action1 = ContextAction(
        step_name="retrieval",
        input_meta={"query": query, "user_id": user_id},
        output_meta={"counts": {k: len(v) for k, v in candidates.items()}}
    )
    db.add(action1); db.commit(); db.refresh(action1)

    # -------------------------
    # Step 2: Ranking
    # -------------------------
    scored, rank_summary = ranking.rank_candidates(candidates, query, top_k=8)
    action2 = ContextAction(
        step_name="ranking",
        input_meta={"retrieval_action": action1.id},
        output_meta={"rank_summary": rank_summary}
    )
    db.add(action2); db.commit(); db.refresh(action2)

    # -------------------------
    # Step 3: Compaction
    # -------------------------
    compacted_text, pieces = compaction.compact(scored, query)
    token_count = len(compacted_text.split())
    action3 = ContextAction(
        step_name="compaction",
        input_meta={"ranking_action": action2.id},
        output_meta={
            "token_count": token_count,
            "pieces": [{"id": p['id'], "type": p['type']} for p in pieces]
        }
    )
    db.add(action3); db.commit(); db.refresh(action3)

    # -------------------------
    # Step 4: Warnings for missing context types
    # -------------------------
    warnings = []
    failure_reason = None
    required_types = {"documents", "history", "metadata"}
    present_types = {p['type'] for p in pieces}
    missing_types = list(required_types - present_types)
    if missing_types:
        warnings.append(f"missing_context_types:{missing_types}")
        f = FailureLog(
            query=query,
            user_id=user_id,
            reason="missing_context",
            details={"missing": missing_types}
        )
        db.add(f); db.commit(); db.refresh(f)
        failure_reason = "missing_context"

    # -------------------------
    # Step 5: Store Context Package
    # -------------------------
    package = ContextPackage(
        query=query,
        user_id=user_id,
        compacted_text=compacted_text,
        token_count=token_count,
        rank_summary=rank_summary,
        failure_reason=failure_reason
    )
    db.add(package); db.commit(); db.refresh(package)

    # Link actions to package
    for act in [action1, action2, action3]:
        act.context_id = package.id
    db.commit()

    # -------------------------
    # Step 6: Build clean human-readable context
    # -------------------------
    readable_context = []
    for p in pieces:
        if p['type'] == 'documents':
            readable_context.append(f"Document: {p.get('text','')}")
        elif p['type'] == 'history':
            readable_context.append(f"History: {p.get('text','')}")
        elif p['type'] == 'metadata':
            md = p.get('metadata', {})
            md_str = ', '.join(f"{k}={v}" for k,v in md.items()) if md else p.get('value','')
            readable_context.append(f"Metadata: {md_str}")

    # resp = {
    #     "context": "\n".join(readable_context),
    #     "source_refs": [p['id'] for p in pieces],
    #     "log_id": str(package.id),
    #     "warnings": warnings
    # }

    # return resp
    # Instead of a single string
    context_array = [
        {"type": p['type'], "text": p['text']}  # p comes from compaction.compact
        for p in pieces
    ]

    resp = {
        "context": context_array,
        "source_refs": [r['source_id'] for r in rank_summary],
        "log_id": package.id,
        "warnings": warnings
    }

    return resp

# -------------------------
# Stats endpoint
# -------------------------
@router.get("/stats")
def context_stats(db: Session = Depends(get_db)):
    from sqlalchemy import func
    total = db.query(models.ContextPackage).count()
    failures = db.query(models.FailureLog).count()
    avg_tokens = db.query(func.avg(models.ContextPackage.token_count)).scalar() or 0
    return {
        "total_queries": total,
        "failures": failures,
        "avg_token_count": int(avg_tokens)
    }
