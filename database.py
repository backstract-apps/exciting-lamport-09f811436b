

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-f5e44b2667f94c60a75bcb9df787dda3-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODA3NDY2ODEsInAiOnsicm9hIjp7Im5zIjpbIjAxOWU5Y2M1LWYyMDEtNzFhNy1iNWJhLTUxMDQ2NDY1NDNjNCJdfSwicnciOnsibnMiOlsiMDE5ZTljYzUtZjIwMS03MWE3LWI1YmEtNTEwNDY0NjU0M2M0Il19fSwicmlkIjoiY2UxNmI1NDAtN2IxMC00ZjYyLTliZGQtNWQ1ZGI3OTVjYjM4In0.FZBkK4iGitSPPduMGzLiZA5LLOKQvioUl6cNF2KSIDgf74LR30K_8dZJvVAqse4k-4KhPKtLkk53XEd-j4h-AQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

