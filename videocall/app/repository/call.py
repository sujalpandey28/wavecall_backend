import asyncio
from datetime import datetime, timezone
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.routers.websocket import manager
from app import schemas, models
from app.repository.user import generate_unique_id
from app.database import SessionLocal


async def request_call(request: schemas.CallRequest, token_data: schemas.TokenData, db:Session ):

    user= db.query(models.User).filter(models.User.user_id == token_data.user_id).first()
    if not user:
        raise HTTPException(status_code=404 , detail="user not found")
    
    call = models.CallRequest(
        request_id = generate_unique_id(),
        caller_id = token_data.user_id,
        call_type = request.call_type,
        receiver_id=request.receiver_id,
        status=models.CallStatus.RINGING,
    )

    db.add(call)
    db.commit()
    db.refresh(call)

    if request.receiver_id not in manager.active_connections:
        call.status = models.CallStatus.MISSED
        db.commit()

        return {
        "message": "User is offline",
        "request_id": call.request_id
        }
    

    await manager.send_to_user(
        request.receiver_id,
        {
            "event": "incoming_call",
            "request_id": call.request_id,
            "caller_id": token_data.user_id,
            "call_type": request.call_type,
            "first_name": user.first_name,
            "last_name": user.last_name,
        },
    )
    asyncio.create_task(
        missed_call(
            call.request_id
        )
    )
    return {
        "message": "Call request sent",
        "rquest_id": call.request_id
    }

async def accept_call(request: schemas.AcceptCall ,db: Session):

    call = db.query(models.CallRequest).filter(models.CallRequest.request_id == request.request_id).first()
    if not call:
        raise HTTPException(status_code=404,detail="Caller Not Found")
    
    call.status = models.CallStatus.ACCEPTED
    call.started_at = datetime.now(timezone.utc)
    db.commit()


    await manager.send_to_user(
        request.caller_id,
        
        {
            "event": "call_accepted",
            "message": "accepted by receiver",
            "request_id": request.request_id
        }
    )
    print("Caller ID:", request.caller_id)
    return {
        "message": "Call accepted"
    }

async def reject_call(request: schemas.RejectCall, db:Session):

    call =db.query(models.CallRequest).filter(models.CallRequest.request_id ==request.request_id).first()
    if not call:
        raise HTTPException(status_code= 404, detail="Call not found")
    
    call.status = models.CallStatus.REJECTED
    db.commit()

    await manager.send_to_user(
        request.caller_id,
        
        {
            "event": "call_rejected",
            "message": "rejected by receiver"
        }
    )
    print("Caller ID:", request.caller_id)
    return {
        "message": "Call rejected",
        "request_id": request.request_id
    }

async def ended_call(request: schemas.EndedCall, db:Session):

    call =db.query(models.CallRequest).filter(models.CallRequest.request_id == request.request_id).first()
    if not call:
        raise HTTPException(status_code= 404, detail="Call not found")

    call.status = models.CallStatus.COMPLETED 
    call.ended_at = datetime.now(timezone.utc)
    if call.started_at:
        call.duration = int(
            (call.ended_at - call.started_at).total_seconds()
        )
    db.commit()

    await manager.send_to_user(
        request.receiver_id,
        
        {
            "event": "call_ended",
            "message": "call ended"
        }
    )
    print("Caller ID:", request.receiver_id)
    return {
        "message": "call ended",
        "request_id": request.request_id
    }

def getcalls(token_data: schemas.TokenData,db:Session):
    calls = db.query(models.CallRequest).filter(
        (models.CallRequest.caller_id == token_data.user_id) | (models.CallRequest.receiver_id == token_data.user_id)
        ).order_by(models.CallRequest.created_at.desc()).all()
    
    if not calls:
        raise HTTPException(status_code=404, detail="Calls Does Not Exist")

    response =[]

    for call in calls:
            if (call.caller_id == token_data.user_id):
                direction = "outgoing"
                other_user_id = call.receiver_id
            else:
                direction = "incoming"
                other_user_id =call.caller_id

            other_user = (
                db.query(models.User)
                .filter(models.User.user_id == other_user_id)
                .first()
                )       
        
            response.append({
            "request_id": call.request_id,
            "other_user_id": other_user_id,
            "first_name":other_user.first_name,
            "last_name":other_user.last_name,
            "direction": direction,
            "call_type": call.call_type.value,
            "status": call.status.value,
            "duration": call.duration,
            "created_at": call.created_at,
            "started_at": call.started_at,
            "ended_at": call.ended_at,
        })
    return response

async def missed_call(request_id :str):
    await asyncio.sleep(30)
    db= SessionLocal()

    try:
        call = db.query(models.CallRequest).filter(models.CallRequest.request_id == request_id).first()

        if not call:
            return HTTPException(status_code=404, detail="call not found")
        
        if call.status == models.CallStatus.RINGING:
            call.status = models.CallStatus.MISSED
            db.commit()

            await manager.send_to_user(
                call.caller_id,
                {
                    "event": "call_missed",
                    "request_id": call.request_id
                }
            )

            await manager.send_to_user(
                call.receiver_id,
                {
                    "event": "call_missed",
                    "request_id": call.request_id,
                }
            )

    finally:
        db.close()


def userStatus(user_id:str):
    is_active = user_id in manager.active_connections

    return {
        "user_id": user_id,
        "is_active":is_active
    }

