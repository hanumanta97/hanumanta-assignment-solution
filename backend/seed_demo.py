from .database import SessionLocal, Base, engine
from .models import Document, UserHistory, OperationalMetadata

def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    docs = [
        Document(title='Risk Policy', content='Company policy regarding shipment risk and insurance procedures.', meta_data={'type':'policy'}),
        Document(title='Shipment X Incident', content='Incident report: Shipment X delayed due to customs hold. Key facts: container 47B, delay 3 days.', meta_data={'type':'incident'}),
        Document(title='Maintenance Log', content='Operational alert: Conveyor belt 2 had an unexpected stop at 2025-11-10.', meta_data={'type':'ops'})
    ]
    for d in docs:
        db.add(d)
    db.add(UserHistory(user_id='c', actions='previous search about dashboard errors'))
    db.add(UserHistory(user_id='ee', actions='previous search about shipment X'))
    db.add(OperationalMetadata(key='system:alerts', value='no critical alerts'))
    db.add(OperationalMetadata(key='dashboard_status', value='degraded'))
    db.commit()
    db.close()
    print('Seeded demo data.')
if __name__ == '__main__':
    seed()
