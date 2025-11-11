from sqlmodel import create_engine, SQLModel

DATABASE_URL = "sqlite:///./addresses.db"
engine = create_engine(DATABASE_URL, echo=False, connect_args={"check_same_thread": False})

def init_db():
    # import models to ensure tables are registered
    from . import models  # noqa: F401
    SQLModel.metadata.create_all(engine)

