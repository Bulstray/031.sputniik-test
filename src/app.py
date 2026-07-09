from fastapi import FastAPI
import uvicorn


from api.api_v1.files import router as files_router
from api.api_v1.alerts import router as alerts_router

from lifespan import lifespan

app = FastAPI(lifespan=lifespan)

app.include_router(files_router)
app.include_router(alerts_router)


if __name__ == "__main__":
    uvicorn.run(app)
