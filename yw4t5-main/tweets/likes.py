from datetime import datetime
from sqlalchemy.orm import Session
from core.models import Follower, User

def follow_user(session: Session, from_user_id: int, to_username: str):
    to_user = session.query(User).filter(User.username == to_username).first()
    if not to_user:
        raise ValueError("bu odam topilmadi")
    if from_user_id == to_user.id:
        raise ValueError("oziga obuna bolbn bolmid")
    if session.query(Follower).filter(Follower.from_user == from_user_id, Follower.to_user == to_user.id).first():
        raise ValueError("obuna bolngan")
    new_follow = Follower(from_user=from_user_id, to_user=to_user.id, created_at=datetime.now())
    session.add(new_follow)
    session.commit()

def unfollow_user(session: Session, from_user_id: int, to_username: str):
    to_user = session.query(User).filter(User.username == to_username).first()
    if not to_user:
        raise ValueError("odam toplmad")
    follow = session.query(Follower).filter(Follower.from_user == from_user_id, Follower.to_user == to_user.id).first()
    if follow:
        session.delete(follow)
        session.commit()
    else:
        raise ValueError("obuna bolnmagan")

def get_following(session: Session, user_id: int):
    following = session.query(Follower).filter(Follower.from_user == user_id).all()
    return [session.query(User).get(f.to_user).username for f in following]

def get_followers(session: Session, user_id: int):
    followers = session.query(Follower).filter(Follower.to_user == user_id).all()
    return [session.query(User).get(f.from_user).username for f in followers]