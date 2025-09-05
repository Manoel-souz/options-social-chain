from fastapi import FastAPI

from sqlalchemy import inspect

from core.db import engine, Base
from apps.api.routers.posts import router as posts_router
from apps.api.routers.analytics import router as analytics_router

app = FastAPI(title="SocialChain API", version="0.1.0")


@app.on_event("startup")
def on_startup() -> None:
	# Criar tabelas se não existirem (para dev). Em prod use Alembic.
	inspector = inspect(engine)
	if not inspector.get_table_names():
		Base.metadata.create_all(bind=engine)


@app.get("/")
def health() -> dict:
	return {"status": "ok", "service": "socialchain"}


app.include_router(posts_router)
app.include_router(analytics_router)
