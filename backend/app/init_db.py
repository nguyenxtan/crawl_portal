from app.database import engine, Base
from app.models import User, Category, Story, Job
from app.routes.auth import hash_password
from sqlalchemy.orm import sessionmaker

def init_db():
    Base.metadata.create_all(bind=engine)
    print("✓ Database tables created")

def seed_admin_user():
    SessionLocal = sessionmaker(bind=engine)
    db = SessionLocal()

    existing_admin = db.query(User).filter(User.email == "admin@example.com").first()
    if existing_admin:
        print("✓ Admin user already exists")
        db.close()
        return

    admin = User(
        email="admin@example.com",
        password_hash=hash_password("admin123456")
    )
    db.add(admin)
    db.commit()
    print("✓ Admin user created: admin@example.com / admin123456")
    db.close()

if __name__ == "__main__":
    init_db()
    seed_admin_user()
