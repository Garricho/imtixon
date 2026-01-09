import bcrypt
from datetime import datetime
from sqlalchemy.orm import Session
from core.models import User


def register_user(session: Session):
    print("\n📝 registratsa")
    username = input("Username: ").strip()
    if session.query(User).filter(User.username == username).first():
        print("❌ Username bor!")
        return None

    email = input("Email: ").strip()
    password = input("parol: ").strip()
    if len(password) < 4:
        print("❌ parol hato!")
        return None

    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

    user = User(
        username=username,
        email=email,
        password=hashed,
        created_at=datetime.utcnow()
    )
    session.add(user)
    session.commit()
    print(f"✅ @{username} muafaqyatli otlnd!")
    return user.id