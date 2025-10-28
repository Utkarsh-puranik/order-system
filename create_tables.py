# Now, we’ll tell SQLAlchemy to create these tables inside your SQLite database.

from database import engine, Base
import models

print("Creating database tables...")
Base.metadata.create_all(bind=engine)
print("Tables created successfully!")