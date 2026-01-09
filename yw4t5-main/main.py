from core.db_settings import engine, SessionLocal
from core.models import Base
from sqlalchemy.orm import Session
from auth.login import login_user
from auth.confirmation import register_user


Base.metadata.create_all(bind=engine)


def start_app():
    session: Session = SessionLocal()
    try:
        print("\n" + "=" * 50)
        print("     Tweet Clone v1.0")
        print("=" * 50)
        while True:
            print("1. kirish")
            print("2. registratsiya")
            print("0. chiqish")
            choice = input("\n→ ").strip()

            if choice == "1":
                user_id = login_user(session)
                if user_id:
                    return user_id
            elif choice == "2":
                user_id = register_user(session)
                if user_id:
                    return user_id
            elif choice == "0":
                print("👋 До свидания!")
                exit(0)
            else:
                print("Выбери 1, 2 или 0!")
    finally:
        session.close()


if __name__ == "__main__":
    while True:
        try:
            user_id = start_app()

            session = SessionLocal()
            try:
                while True:
                    print("     asosi menu")
                    print("1.   tvit yozish")
                    print("2.   mening tvitlarim")
                    print("3.   hamani tvitlari")
                    print("4.   odamlar")
                    print("5.   obuna bolish")
                    print("6.   obunani qaytib olis")
                    print("7.   men obuna bolgan odamlar")
                    print("8.   meni obunachilarim")
                    print("0.   asosiy menuga")

                    choice = input("\n→ ").strip()

                    if choice == "1":
                        text = input("tvit: ").strip()
                        if text:
                            from tweets.crud import create_tweet

                            create_tweet(session, user_id, text)
                            print("✅ joylandi!")

                    elif choice == "2":
                        from tweets.crud import get_user_tweets

                        tweets = get_user_tweets(session, user_id)
                        if not tweets:
                            print("tvitlar mavjud emas")
                        else:
                            for t in tweets:
                                print(f"[{t.created_at.strftime('%H:%M')}] {t.tweet[:50]}...")

                    elif choice == "3":
                        from tweets.crud import get_all_tweets
                        from core.models import User

                        all_tweets = get_all_tweets(session)
                        print("\nohirgi tvitlar:")
                        for t in all_tweets[:10]:
                            user = session.query(User).get(t.user_id)
                            print(f"@{user.username}: {t.tweet[:70]}...")

                    elif choice == "4":
                        from core.models import User

                        users = session.query(User).all()
                        print(f"\n👥 hama odamlarr ({len(users)}):")
                        for u in users:
                            print(f"  @{u.username} (с {u.created_at.date()})")

                    elif choice == "5":
                        username = input("imga obuna bolish? @").strip()
                        try:
                            from tweets.likes import follow_user

                            follow_user(session, user_id, username)
                            print(f"✅ obuna bolindi @{username}")
                        except ValueError as e:
                            print(f"❌ {e}")

                    elif choice == "6":
                        username = input("kmdan qaytib olish? @").strip()
                        try:
                            from tweets.likes import unfollow_user

                            unfollow_user(session, user_id, username)
                            print(f"✅ obuna qaytib olnd @{username}")
                        except ValueError as e:
                            print(f"❌ {e}")

                    elif choice == "7":
                        from tweets.likes import get_following

                        following = get_following(session, user_id)
                        print(f"\n👥 obuna bolingan ({len(following)}):")
                        if following:
                            for username in following:
                                print(f"  @{username}")
                        else:
                            print("  hech kmgaobuna bolmagansiz")

                    elif choice == "8":
                        from tweets.likes import get_followers

                        followers = get_followers(session, user_id)
                        print(f"\n🫂 siizni obunachilaringiz ({len(followers)}):")
                        if followers:
                            for username in followers:
                                print(f"  @{username}")
                        else:
                            print("  obunachilaringiz yoq")

                    elif choice == "0":
                        print("asosi menuga...")
                        session.close()
                        break

                    else:
                        print("❌ bunday kamanda mavjud emas")
            finally:
                session.close()

        except KeyboardInterrupt:
            print("\n\n⚠️  malumotlar saqland.")
            break
        except Exception as e:
            print(f"⚠️  hato: {e}")
            continue