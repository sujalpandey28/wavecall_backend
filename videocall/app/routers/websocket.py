from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.websocket.wsmanager import manager


router =APIRouter()

@router.websocket("/ws/{user_id}")
async def websocket_endpoint(websocket:WebSocket, user_id: str):
    await manager.connect(user_id, websocket)
    try:
        while True:
            data =  await websocket.receive_text()
            print(
                f"Message from {user_id}: {data}"
            )
            await websocket.send_text("WebSocket working")
    except WebSocketDisconnect:
         print(f"{user_id} disconnected")

    finally:
        await manager.disconnect(user_id)
    
    