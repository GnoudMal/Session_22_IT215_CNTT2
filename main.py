from fastapi import FastAPI
from database import base, engine
from routers.auth import router as router_user
from routers.user import router as router_profile

base.metadata.create_all(bind=engine)

app = FastAPI(title="API Cua Duc")

app.include_router(router_user)
app.include_router(router_profile)