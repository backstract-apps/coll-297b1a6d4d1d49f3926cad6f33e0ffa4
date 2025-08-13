from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Roles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None


class ReadRoles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None
    class Config:
        from_attributes = True


class UserRoles(BaseModel):
    user_id: Optional[int]=None
    role_id: Optional[int]=None


class ReadUserRoles(BaseModel):
    user_id: Optional[int]=None
    role_id: Optional[int]=None
    class Config:
        from_attributes = True




class PutUsersId(BaseModel):
    id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRolesId(BaseModel):
    id: Optional[int]=None
    role_name: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserRoles(BaseModel):
    user_id: Optional[int]=None
    role_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutUserRolesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    role_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostRoles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True

