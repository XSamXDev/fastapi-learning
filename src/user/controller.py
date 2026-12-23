from src.user.dtos import UserSchema, LoginSchema
from sqlalchemy.orm import Session
from fastapi import HTTPException, status, Request,BackgroundTasks
from src.user.models import UserModel
from pwdlib import PasswordHash
import jwt
from os import getenv
from dotenv import load_dotenv
from datetime import datetime, timedelta
from jwt.exceptions import InvalidTokenError
from src.utils.mail import send_email

load_dotenv()
JWT_SECRET = getenv("JWT_SECRET_KEY")
JWT_ALGORITHM = getenv("JWT_ALGORITHM")
EXPIRY_TIME = getenv("EXPIRATION_TIME")

password_hash = PasswordHash.recommended()


def get_password_hash(password):
    return password_hash.hash(password)


def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)


async def register(body: UserSchema, db: Session,bg_task:BackgroundTasks):
    is_user = db.query(UserModel).filter(UserModel.username == body.username).first()
    if is_user:
        raise HTTPException(status_code=400, detail="Username already exists.....")
    is_user = db.query(UserModel).filter(UserModel.email == body.email).first()
    if is_user:
        raise HTTPException(status_code=400, detail="Email already exists.....")

    hash_password = get_password_hash(body.password)
    new_user = UserModel(
        name=body.name,
        username=body.username,
        hash_password=hash_password,
        email=body.email,
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    # Send mail confirmation
    bg_task.add_task(send_email,[new_user.email])

    return new_user


def login_user(body: LoginSchema, db: Session):
    user = db.query(UserModel).filter(UserModel.username == body.username).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Username is incorrect "
        )
    if not verify_password(body.password, user.hash_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Password is incorrect "
        )

    exp_time = datetime.now() + timedelta(hours=int(EXPIRY_TIME))
    # exp_time = datetime.now() + timedelta(seconds=60)
    token = jwt.encode(
        {"_id": user.id, "exp": exp_time.timestamp()},
        JWT_SECRET,
        JWT_ALGORITHM,
    )
    return {"token": token}


def is_authenticated(request: Request, db: Session):
    try:
        token = request.headers.get("authorization")
        if not token:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail="You are unauthorized"
            )
        token = token.split(" ")[-1]
        data = jwt.decode(token, JWT_SECRET, JWT_ALGORITHM)
        user_id = data.get("_id")

        user = db.query(UserModel).filter(UserModel.id == user_id).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail="You are unauthorized"
            )

        return user
    except InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="You are unauthorized"
        )
