from sqlalchemy.orm import Session
from tweets.crud import create_tweet, get_user_tweets, get_all_tweets
from core.models import User, Tweet


def main_menu(user_id: int, session: Session):
    while True:
        print("\n" + "📱" * 20)
        print("     ГЛАВНОЕ МЕНЮ")
        print("📱" * 20)
        print("1. ✍️  Написать твит")
        print("2. 👀  Мои твиты")
        print("3. 🌐  Все твиты")
        print("4. 👥  Пользователи")
        print("0. 🚪  Выход")

        choice = input("\n→ ").strip()

        if choice == "1":
            text = input("Твой твит: ").strip()
            if text:
                create_tweet(session, user_id, text)
                print("✅ Опубликовано!")

        elif choice == "2":
            tweets = get_user_tweets(session, user_id)
            if not tweets:
                print("📭 У тебя нет твитов")
            else:
                for t in tweets:
                    print(f"[{t.created_at.strftime('%H:%M')}] {t.tweet[:50]}...")

        elif choice == "3":
            all_tweets = get_all_tweets(session)
            print("\n📈 Последние твиты:")
            for t in all_tweets[:5]:
                user = session.query(User).get(t.user_id)
                print(f"@{user.username}: {t.tweet[:50]}...")

        elif choice == "4":
            users = session.query(User).limit(10).all()
            print("\n👥 Пользователи:")
            for u in users:
                print(f"  @{u.username} (с {u.created_at.date()})")

        elif choice == "0":
            print("👋 До свидания!")
            break

        else:
            print("❌ Нет такой команды")