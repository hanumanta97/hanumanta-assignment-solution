from sqlalchemy.orm import Session
import models

def get_candidates(db: Session, query: str, user_id: str, top_n:int=10):
    docs = db.query(models.Document).filter(models.Document.content.ilike(f"%{query}%")).limit(top_n).all()
    history = db.query(models.UserHistory).filter(models.UserHistory.user_id == user_id).order_by(models.UserHistory.timestamp.desc()).limit(5).all()
    meta = db.query(models.OperationalMetadata).order_by(models.OperationalMetadata.timestamp.desc()).limit(5).all()
    return {"documents": docs, "history": history, "metadata": meta}
