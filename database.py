from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# -----------------------------------------
# Database URL
# mysqlclient driver → "mysql+mysqldb"
# -----------------------------------------
DATABASE_URL = "mysql+mysqldb://root:mysrisql@localhost:3306/fastapi_products"

# -----------------------------------------
# Create the SQLAlchemy Engine
# echo=True prints all SQL queries (disable in production)
# -----------------------------------------
engine = create_engine(
    DATABASE_URL,
    echo=True,
    pool_pre_ping=True, 
)

# -----------------------------------------
# Create a SessionLocal class 
# (each request gets its own DB session)
# -----------------------------------------
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# -----------------------------------------
# Base class for ORM models
# -----------------------------------------
Base = declarative_base()

# -----------------------------------------
# Dependency → to be used in routes
# -----------------------------------------
def get_db():
    """
    Creates a new DB session per request and ensures it closes.
    Use in FastAPI with: db: Session = Depends(get_db)
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
