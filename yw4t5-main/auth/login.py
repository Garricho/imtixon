import bcrypt
from sqlalchemy.orm import Session
from core.models import User


def login_user(session: Session):
    print("\n🔐 krsh")
    username = input("Username: ").strip()
    password = input("parol: ").strip()

    user = session.query(User).filter(User.username == username).first()
    if not user:
        print("❌ htolik odam toplmadi!")
        return None

    if bcrypt.checkpw(password.encode(), user.password.encode()):
        print(f"✅hush kebsz, @{username}!")
        return user.id
    else:
        print("❌ parol notor!")
        return None