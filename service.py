from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_recipes(request: Request, db: Session):

    query = db.query(models.Recipes)

    recipes_all = query.all()
    recipes_all = (
        [new_data.to_dict() for new_data in recipes_all] if recipes_all else recipes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_all": recipes_all},
    }
    return res


async def get_meal_plans_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.MealPlans)
    query = query.filter(and_(models.MealPlans.id == id))

    meal_plans_one = query.first()

    meal_plans_one = (
        (
            meal_plans_one.to_dict()
            if hasattr(meal_plans_one, "to_dict")
            else vars(meal_plans_one)
        )
        if meal_plans_one
        else meal_plans_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_one": meal_plans_one},
    }
    return res


async def post_meal_plans(
    request: Request,
    db: Session,
    raw_data: schemas.PostMealPlans,
):
    user_id: Union[int, float] = raw_data.user_id
    plan_name: str = raw_data.plan_name
    start_date_dt: datetime.date = convert_to_datetime(raw_data.start_date_dt)
    plan_structure_json: str = raw_data.plan_structure_json
    is_active: Union[int, float] = raw_data.is_active

    record_to_be_added = {
        "user_id": user_id,
        "is_active": is_active,
        "plan_name": plan_name,
        "start_date_dt": start_date_dt,
        "plan_structure_json": plan_structure_json,
    }
    new_meal_plans = models.MealPlans(**record_to_be_added)
    db.add(new_meal_plans)
    db.commit()
    # db.refresh(new_meal_plans)
    meal_plans_inserted_record = new_meal_plans.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_inserted_record": meal_plans_inserted_record},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    caloric_target: Union[int, float] = raw_data.caloric_target
    macro_split_json: str = raw_data.macro_split_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
        "caloric_target": caloric_target,
        "macro_split_json": macro_split_json,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_meal_plans_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMealPlansId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    plan_name: str = raw_data.plan_name
    start_date_dt: datetime.date = convert_to_datetime(raw_data.start_date_dt)
    plan_structure_json: str = raw_data.plan_structure_json
    is_active: Union[int, float] = raw_data.is_active

    query = db.query(models.MealPlans)
    query = query.filter(and_(models.MealPlans.id == id))
    meal_plans_edited_record = query.first()

    if meal_plans_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "is_active": is_active,
            "plan_name": plan_name,
            "start_date_dt": start_date_dt,
            "plan_structure_json": plan_structure_json,
        }.items():
            setattr(meal_plans_edited_record, key, value)

        db.commit()

        # db.refresh(meal_plans_edited_record)

        meal_plans_edited_record = (
            meal_plans_edited_record.to_dict()
            if hasattr(meal_plans_edited_record, "to_dict")
            else vars(meal_plans_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_edited_record": meal_plans_edited_record},
    }
    return res


async def get_food_entries(request: Request, db: Session):

    query = db.query(models.FoodEntries)

    food_entries_all = query.all()
    food_entries_all = (
        [new_data.to_dict() for new_data in food_entries_all]
        if food_entries_all
        else food_entries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_entries_all": food_entries_all},
    }
    return res


async def post_food_entries(
    request: Request,
    db: Session,
    raw_data: schemas.PostFoodEntries,
):
    user_id: Union[int, float] = raw_data.user_id
    entry_date_dt: str = convert_to_datetime(raw_data.entry_date_dt)
    meal_type: str = raw_data.meal_type
    recipe_id: Union[int, float] = raw_data.recipe_id
    calories_consumed: Union[int, float] = raw_data.calories_consumed

    record_to_be_added = {
        "user_id": user_id,
        "meal_type": meal_type,
        "recipe_id": recipe_id,
        "entry_date_dt": entry_date_dt,
        "calories_consumed": calories_consumed,
    }
    new_food_entries = models.FoodEntries(**record_to_be_added)
    db.add(new_food_entries)
    db.commit()
    # db.refresh(new_food_entries)
    food_entries_inserted_record = new_food_entries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_entries_inserted_record": food_entries_inserted_record},
    }
    return res


async def put_food_entries_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutFoodEntriesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    entry_date_dt: str = convert_to_datetime(raw_data.entry_date_dt)
    meal_type: str = raw_data.meal_type
    recipe_id: Union[int, float] = raw_data.recipe_id
    calories_consumed: Union[int, float] = raw_data.calories_consumed

    query = db.query(models.FoodEntries)
    query = query.filter(and_(models.FoodEntries.id == id))
    food_entries_edited_record = query.first()

    if food_entries_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "meal_type": meal_type,
            "recipe_id": recipe_id,
            "entry_date_dt": entry_date_dt,
            "calories_consumed": calories_consumed,
        }.items():
            setattr(food_entries_edited_record, key, value)

        db.commit()

        # db.refresh(food_entries_edited_record)

        food_entries_edited_record = (
            food_entries_edited_record.to_dict()
            if hasattr(food_entries_edited_record, "to_dict")
            else vars(food_entries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_entries_edited_record": food_entries_edited_record},
    }
    return res


async def delete_food_entries_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.FoodEntries)
    query = query.filter(and_(models.FoodEntries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        food_entries_deleted = record_to_delete.to_dict()
    else:
        food_entries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_entries_deleted": food_entries_deleted},
    }
    return res


async def get_recipes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))

    recipes_one = query.first()

    recipes_one = (
        (
            recipes_one.to_dict()
            if hasattr(recipes_one, "to_dict")
            else vars(recipes_one)
        )
        if recipes_one
        else recipes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_one": recipes_one},
    }
    return res


async def post_recipes(
    request: Request,
    db: Session,
    raw_data: schemas.PostRecipes,
):
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    instructions: str = raw_data.instructions
    total_calories: Union[int, float] = raw_data.total_calories
    macros_json: str = raw_data.macros_json

    record_to_be_added = {
        "name": name,
        "user_id": user_id,
        "macros_json": macros_json,
        "instructions": instructions,
        "total_calories": total_calories,
    }
    new_recipes = models.Recipes(**record_to_be_added)
    db.add(new_recipes)
    db.commit()
    # db.refresh(new_recipes)
    recipes_inserted_record = new_recipes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_inserted_record": recipes_inserted_record},
    }
    return res


async def get_food_entries_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.FoodEntries)
    query = query.filter(and_(models.FoodEntries.id == id))

    food_entries_one = query.first()

    food_entries_one = (
        (
            food_entries_one.to_dict()
            if hasattr(food_entries_one, "to_dict")
            else vars(food_entries_one)
        )
        if food_entries_one
        else food_entries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_entries_one": food_entries_one},
    }
    return res


async def get_meal_plans(request: Request, db: Session):

    query = db.query(models.MealPlans)

    meal_plans_all = query.all()
    meal_plans_all = (
        [new_data.to_dict() for new_data in meal_plans_all]
        if meal_plans_all
        else meal_plans_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_all": meal_plans_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    caloric_target: Union[int, float] = raw_data.caloric_target
    macro_split_json: str = raw_data.macro_split_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
            "caloric_target": caloric_target,
            "macro_split_json": macro_split_json,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def put_recipes_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRecipesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    instructions: str = raw_data.instructions
    total_calories: Union[int, float] = raw_data.total_calories
    macros_json: str = raw_data.macros_json

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))
    recipes_edited_record = query.first()

    if recipes_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "user_id": user_id,
            "macros_json": macros_json,
            "instructions": instructions,
            "total_calories": total_calories,
        }.items():
            setattr(recipes_edited_record, key, value)

        db.commit()

        # db.refresh(recipes_edited_record)

        recipes_edited_record = (
            recipes_edited_record.to_dict()
            if hasattr(recipes_edited_record, "to_dict")
            else vars(recipes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_edited_record": recipes_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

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
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_meal_plans_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.MealPlans)
    query = query.filter(and_(models.MealPlans.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        meal_plans_deleted = record_to_delete.to_dict()
    else:
        meal_plans_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_deleted": meal_plans_deleted},
    }
    return res


async def delete_recipes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        recipes_deleted = record_to_delete.to_dict()
    else:
        recipes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_deleted": recipes_deleted},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash = oneRecord["password_hash"]
        password_valid = md5_crypt.verify(password_hash, password_hash)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import datetime
    import jwt

    secret_key = """1RlHPcbFver3phJkqdw9EXFgKngJj9UHsRd6uZei_A4="""
    bs_jwt_payload = {
        "exp": int(datetime.datetime.now(datetime.timezone.utc).timestamp() + 43200),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password_hash)

    record_to_be_added = {"email": email, "password_hash": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
