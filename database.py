

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-50fa2cf2ab66477aa7085a79bad89eec-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzAyOTE1NTcsInAiOnsicm9hIjp7Im5zIjpbImUwOTc2ZjlkLTM0YTUtNGMwOS1hYmYwLTA5NmEwZDIxY2ZhMyJdfSwicnciOnsibnMiOlsiZTA5NzZmOWQtMzRhNS00YzA5LWFiZjAtMDk2YTBkMjFjZmEzIl19fSwicmlkIjoiYzcwMmY1YzYtN2FlZS00ZTY3LTk0NjEtYzA1M2RkOWVjNDAwIn0.WWYO4ZG7mefmrKBRSg_DaWnnoW3XlNj2PUpVjXRLt2z_0fE76OiDmCcZfB7FfInNT027u4QtkJLom2Tbci4JAQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

