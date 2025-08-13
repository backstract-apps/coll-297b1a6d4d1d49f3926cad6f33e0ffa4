from sqlalchemy.orm import Session, aliased
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )
    res = {
        "users_all": users_all,
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "users_one": users_one,
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    created_at: str = raw_data.created_at

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "username": username,
            "created_at": created_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )
    res = {
        "users_edited_record": users_edited_record,
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete
    res = {
        "users_deleted": users_deleted,
    }
    return res


async def get_roles(db: Session):

    query = db.query(models.Roles)

    roles_all = query.all()
    roles_all = (
        [new_data.to_dict() for new_data in roles_all] if roles_all else roles_all
    )
    res = {
        "roles_all": roles_all,
    }
    return res


async def get_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    roles_one = query.first()

    roles_one = (
        (roles_one.to_dict() if hasattr(roles_one, "to_dict") else vars(roles_one))
        if roles_one
        else roles_one
    )

    res = {
        "roles_one": roles_one,
    }
    return res


async def put_roles_id(db: Session, raw_data: schemas.PutRolesId):
    id: int = raw_data.id
    role_name: str = raw_data.role_name
    description: str = raw_data.description

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))
    roles_edited_record = query.first()

    if roles_edited_record:
        for key, value in {
            "id": id,
            "role_name": role_name,
            "description": description,
        }.items():
            setattr(roles_edited_record, key, value)

        db.commit()
        db.refresh(roles_edited_record)

        roles_edited_record = (
            roles_edited_record.to_dict()
            if hasattr(roles_edited_record, "to_dict")
            else vars(roles_edited_record)
        )
    res = {
        "roles_edited_record": roles_edited_record,
    }
    return res


async def delete_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        roles_deleted = record_to_delete.to_dict()
    else:
        roles_deleted = record_to_delete
    res = {
        "roles_deleted": roles_deleted,
    }
    return res


async def get_user_roles(db: Session):

    query = db.query(models.UserRoles)

    user_roles_all = query.all()
    user_roles_all = (
        [new_data.to_dict() for new_data in user_roles_all]
        if user_roles_all
        else user_roles_all
    )
    res = {
        "user_roles_all": user_roles_all,
    }
    return res


async def get_user_roles_id(db: Session, id: int):

    query = db.query(models.UserRoles)
    query = query.filter(and_(models.UserRoles.id == id))

    user_roles_one = query.first()

    user_roles_one = (
        (
            user_roles_one.to_dict()
            if hasattr(user_roles_one, "to_dict")
            else vars(user_roles_one)
        )
        if user_roles_one
        else user_roles_one
    )

    res = {
        "user_roles_one": user_roles_one,
    }
    return res


async def post_user_roles(db: Session, raw_data: schemas.PostUserRoles):
    user_id: int = raw_data.user_id
    role_id: int = raw_data.role_id

    record_to_be_added = {"role_id": role_id, "user_id": user_id}
    new_user_roles = models.UserRoles(**record_to_be_added)
    db.add(new_user_roles)
    db.commit()
    db.refresh(new_user_roles)
    user_roles_inserted_record = new_user_roles.to_dict()

    res = {
        "user_roles_inserted_record": user_roles_inserted_record,
    }
    return res


async def put_user_roles_id(db: Session, raw_data: schemas.PutUserRolesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    role_id: int = raw_data.role_id

    query = db.query(models.UserRoles)
    query = query.filter(and_(models.UserRoles.id == id))
    user_roles_edited_record = query.first()

    if user_roles_edited_record:
        for key, value in {"id": id, "role_id": role_id, "user_id": user_id}.items():
            setattr(user_roles_edited_record, key, value)

        db.commit()
        db.refresh(user_roles_edited_record)

        user_roles_edited_record = (
            user_roles_edited_record.to_dict()
            if hasattr(user_roles_edited_record, "to_dict")
            else vars(user_roles_edited_record)
        )
    res = {
        "user_roles_edited_record": user_roles_edited_record,
    }
    return res


async def delete_user_roles_id(db: Session, id: int):

    query = db.query(models.UserRoles)
    query = query.filter(and_(models.UserRoles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_roles_deleted = record_to_delete.to_dict()
    else:
        user_roles_deleted = record_to_delete
    res = {
        "user_roles_deleted": user_roles_deleted,
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    created_at: str = raw_data.created_at

    try:
        print(users_inserted_record)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def post_roles(db: Session, raw_data: schemas.PostRoles):
    role_name: str = raw_data.role_name
    description: str = raw_data.description

    record_to_be_added = {"role_name": role_name, "description": description}
    new_roles = models.Roles(**record_to_be_added)
    db.add(new_roles)
    db.commit()
    db.refresh(new_roles)
    roles_inserted_record = new_roles.to_dict()

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def get_dictionary(db: Session):

    try:
        person = {"name": "Alice", "age": 30, "city": "New York"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"list": person},
    }
    return res


async def get_list(db: Session):

    user_var: str = "shivam"

    try:
        fruits = ["apple", "banana", "cherry"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    user_list = []  # Creating new list

    # Get element at index 0 from the list 'user_list'
    user_var = user_list[0]
    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"list": fruits},
    }
    return res
