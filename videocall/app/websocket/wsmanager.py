from fastapi import WebSocket

class ConnectionManager:
    def __init__(self):
        self.active_connections = {}

    async def broadcast(self, message: dict):

        disconnected = []

        for user_id, websocket in self.active_connections.items():

            try:
                await websocket.send_json(message)

            except Exception:
                disconnected.append(user_id)

        for user_id in disconnected:
            self.active_connections.pop(user_id, None)

    async def connect(self, user_id: str , websocket:WebSocket):
        await websocket.accept()
        self.active_connections[user_id] =websocket

        await self.broadcast({
        "event": "user_online",
        "user_id": user_id
    })

    async def disconnect(self, user_id:str):
        self.active_connections.pop(user_id, None)
        
        await self.broadcast({
        "event": "user_offline",
        "user_id": user_id
    })

    async def send_to_user(self, user_id: str, message:dict):
        websocket =self.active_connections.get(user_id)
        print("SEND TO:", user_id)
        print("MESSAGE:", message)
        if websocket:
            print("FOUND WEBSOCKET")
            await websocket.send_json(message)
            print("MESSAGE SENT")
        else:
            print("WEBSOCKET NOT FOUND")

manager = ConnectionManager()

