from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class AttendanceSessions(BaseModel):
    student_id: int
    session_date_dt: Any
    status: str
    fee_credited: float
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAttendanceSessions(BaseModel):
    student_id: int
    session_date_dt: Any
    status: str
    fee_credited: float
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Organizations(BaseModel):
    user_id: int
    name: str
    address: Optional[str]=None
    contact_number: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadOrganizations(BaseModel):
    user_id: int
    name: str
    address: Optional[str]=None
    contact_number: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Students(BaseModel):
    organization_id: int
    full_name: str
    instrument: str
    per_class_fee: float
    created_at_dt: Optional[Any]=None


class ReadStudents(BaseModel):
    organization_id: int
    full_name: str
    instrument: str
    per_class_fee: float
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostAttendanceSessions(BaseModel):
    student_id: int = Field(...)
    session_date_dt: str = Field(..., max_length=100)
    status: str = Field(..., max_length=20)
    fee_credited: Any = Field(...)
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAttendanceSessionsId(BaseModel):
    id: str = Field(..., max_length=100)
    student_id: int = Field(...)
    session_date_dt: str = Field(..., max_length=100)
    status: str = Field(..., max_length=20)
    fee_credited: Any = Field(...)
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrganizations(BaseModel):
    user_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=255)
    address: Optional[str]=None
    contact_number: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrganizationsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    name: str = Field(..., max_length=255)
    address: Optional[str]=None
    contact_number: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostStudents(BaseModel):
    organization_id: Union[int, float] = Field(...)
    full_name: str = Field(..., max_length=255)
    instrument: str = Field(..., max_length=100)
    per_class_fee: Any = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutStudentsId(BaseModel):
    id: str = Field(..., max_length=100)
    organization_id: Union[int, float] = Field(...)
    full_name: str = Field(..., max_length=255)
    instrument: str = Field(..., max_length=100)
    per_class_fee: Any = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAttendanceSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_attendance_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAttendanceSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_attendance_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrganizationsIdQueryParams(BaseModel):
    """Query parameter validation for get_organizations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrganizationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_organizations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetStudentsIdQueryParams(BaseModel):
    """Query parameter validation for get_students_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteStudentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_students_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
