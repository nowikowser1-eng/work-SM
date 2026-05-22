from sqlmodel import SQLModel, Session, create_engine

engine = create_engine("sqlite:///data.db", echo=False)

def init_db() -> None:
    from app import models
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        from sqlmodel import select
        from app.models import User
        if not session.exec(select(User)).first():
            from app.security import hash_password
            session.add(User(username="admin", password_hash=hash_password("admin123"), role="admin"))
            session.add(User(username="manager", password_hash=hash_password("manager123"), role="manager"))
            session.commit()
