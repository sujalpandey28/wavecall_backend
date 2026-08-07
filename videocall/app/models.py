from datetime import datetime, timezone

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Enum
from sqlalchemy.orm import declarative_base
from enum import Enum as PyEnum




Base = declarative_base()

#user
class GenderEnum(str, PyEnum):
    MALE = "MALE"
    FEMALE = "FEMALE"
    NA = "NA"

class RoleEnum(str, PyEnum):
    USER = "user"
    GUIDE = "guide"
    ADMIN = "admin"
    SUPERADMIN = "superadmin"

class User(Base):
    __tablename__ = "users"

    user_id = Column(String, primary_key=True, index=True)
    username = Column(String(64), unique=True, index=True, nullable=True)
    first_name = Column(String(64),nullable=True)
    last_name = Column(String(64),nullable= True)
    gender = Column(Enum(GenderEnum), nullable=False, default=GenderEnum.NA)
    role = Column(Enum(RoleEnum), nullable=False, default=RoleEnum.USER)
    email = Column(String, unique=True, index=True, nullable=True)
    mobile = Column(String, unique=True, index=True, nullable=True)
    password = Column(String, nullable=True)
    pause_all_communication = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)
    last_seen = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=True)
    is_deleted = Column(Boolean, default=False)
    created_at = Column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )
    updated_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )


class CallStatus(str, PyEnum):
    RINGING = "ringing"
    ACCEPTED = "accepted"
    REJECTED = "rejected"
    MISSED = "missed"
    COMPLETED = "completed"

class CallType(str, PyEnum):
    Video = "video"
    Audio = "audio"

class CallRequest(Base):
    __tablename__ = "call_requests"

    request_id = Column(String, primary_key=True)
    caller_id = Column(String, ForeignKey("users.user_id"))
    receiver_id = Column(String, ForeignKey("users.user_id"))
    call_type = Column(Enum(CallType))  # video / audio
    status = Column(Enum(CallStatus), default=CallStatus.RINGING)
    started_at = Column(DateTime(timezone=True), nullable=True)

    # When call ended
    ended_at = Column(DateTime(timezone=True), nullable=True)

    # Duration in seconds
    duration = Column(Integer, default=0)

    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
