from fastapi import FastAPI
from app.core.database import Base, engine
from app.routers import test as test_router

def create_app() -> FastAPI:
    app = FastAPI(title="Psixologik Mini Test")
    Base.metadata.create_all(bind=engine)
    app.include_router(test_router.router)
    @app.get("/health")
    def health(): return {"status": "ok"}
    return app

app = create_app()
