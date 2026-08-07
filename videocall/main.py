
from fastapi import FastAPI
import uvicorn
from app.database import engine, get_db
from fastapi.middleware.cors import CORSMiddleware
from app.routers import user, signup, websocket, call
from app import models
# from chat.ws import chat_socket
# from app.routers.guide import homepage




app = FastAPI()


models.Base.metadata.create_all(bind=engine)

# Define the list of allowed origins
origins = ["*"]

# Configure CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],  # Add other allowed methods as needed
    allow_headers=["*"],  # You can specify specific headers if needed
)

# app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

app.include_router(user.router)
app.include_router(signup.router)
app.include_router(websocket.router)
app.include_router(call.router)



# @app.websocket("/ws/chat/{me}")
# async def websocket_endpoint(
#     websocket: WebSocket,
#     me: str,
#     db = Depends(get_db)
# ):
#     await chat_socket(websocket, me, db)

@app.get("/")
async def root():
    return {"message": "Server running"}


@app.get("/")
def read_root():
    return {"Hello": "World"}


if __name__ == "_main_":
    uvicorn.run(app, host="0.0.0.0", port=8000)