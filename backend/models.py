from sqlalchemy import Column, String, Text, JSON, Float, DateTime, Integer
from sqlalchemy.sql import func
from database import Base
import uuid

def gen_uuid():
    return str(uuid.uuid4())

class Document(Base):
    __tablename__ = "documents"
    id = Column(String, primary_key=True, default=gen_uuid)
    title = Column(String, nullable=True)
    content = Column(Text, nullable=False)
    meta_data = Column(JSON, nullable=True)

class UserHistory(Base):
    __tablename__ = "user_history"
    id = Column(String, primary_key=True, default=gen_uuid)
    user_id = Column(String, index=True)
    actions = Column(Text)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())

class OperationalMetadata(Base):
    __tablename__ = "operational_metadata"
    id = Column(String, primary_key=True, default=gen_uuid)
    key = Column(String)
    value = Column(Text)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())

class ContextPackage(Base):
    __tablename__ = "contexts"
    id = Column(String, primary_key=True, default=gen_uuid)
    query = Column(Text, nullable=False)
    user_id = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    compacted_text = Column(Text, nullable=True)
    token_count = Column(Integer, nullable=True)
    rank_summary = Column(JSON, nullable=True)
    failure_reason = Column(Text, nullable=True)

class ContextAction(Base):
    __tablename__ = "context_actions"
    id = Column(String, primary_key=True, default=gen_uuid)
    context_id = Column(String, nullable=True, index=True)
    step_name = Column(String, nullable=False)
    input_meta = Column(JSON, nullable=True)
    output_meta = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class FailureLog(Base):
    __tablename__ = "failure_logs"
    id = Column(String, primary_key=True, default=gen_uuid)
    query = Column(Text, nullable=True)
    user_id = Column(String, nullable=True)
    reason = Column(Text, nullable=False)
    details = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
