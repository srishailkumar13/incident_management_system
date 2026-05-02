from app.core.db import engine
from app.models.work_item import Base
Base.metadata.create_all(bind=engine)
print("Tables created successfully.")