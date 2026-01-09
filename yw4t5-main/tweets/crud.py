from core.models import Tweet
from sqlalchemy.orm import Session

def create_tweet(session: Session, user_id: int, text: str):
    tweet = Tweet(user_id=user_id, tweet=text)
    session.add(tweet)
    session.commit()
    return tweet.id

def get_user_tweets(session: Session, user_id: int):
    return session.query(Tweet).filter(Tweet.user_id == user_id)\
        .order_by(Tweet.created_at.desc()).all()

def get_all_tweets(session: Session):
    return session.query(Tweet).order_by(Tweet.created_at.desc()).all()