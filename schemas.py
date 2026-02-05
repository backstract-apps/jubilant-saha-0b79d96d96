from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    caloric_target: Optional[Union[int, float]]=None
    macro_split_json: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    caloric_target: Optional[Union[int, float]]=None
    macro_split_json: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Recipes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    instructions: Optional[str]=None
    total_calories: Optional[Union[int, float]]=None
    macros_json: Optional[str]=None


class ReadRecipes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    instructions: Optional[str]=None
    total_calories: Optional[Union[int, float]]=None
    macros_json: Optional[str]=None
    class Config:
        from_attributes = True


class MealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    plan_name: Optional[str]=None
    start_date_dt: Optional[datetime.date]=None
    plan_structure_json: Optional[str]=None
    is_active: Optional[Union[int, float]]=None


class ReadMealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    plan_name: Optional[str]=None
    start_date_dt: Optional[datetime.date]=None
    plan_structure_json: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class FoodEntries(BaseModel):
    user_id: Optional[Union[int, float]]=None
    entry_date_dt: Optional[Any]=None
    meal_type: Optional[str]=None
    recipe_id: Optional[Union[int, float]]=None
    calories_consumed: Optional[Union[int, float]]=None


class ReadFoodEntries(BaseModel):
    user_id: Optional[Union[int, float]]=None
    entry_date_dt: Optional[Any]=None
    meal_type: Optional[str]=None
    recipe_id: Optional[Union[int, float]]=None
    calories_consumed: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True




class PostMealPlans(BaseModel):
    user_id: Optional[Any]=None
    plan_name: Optional[str]=None
    start_date_dt: Optional[Any]=None
    plan_structure_json: Optional[str]=None
    is_active: Optional[Any]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    caloric_target: Optional[Any]=None
    macro_split_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMealPlansId(BaseModel):
    id: Any = Field(...)
    user_id: Optional[Any]=None
    plan_name: Optional[str]=None
    start_date_dt: Optional[Any]=None
    plan_structure_json: Optional[str]=None
    is_active: Optional[Any]=None

    class Config:
        from_attributes = True



class PostFoodEntries(BaseModel):
    user_id: Optional[Any]=None
    entry_date_dt: Optional[str]=None
    meal_type: Optional[str]=None
    recipe_id: Optional[Any]=None
    calories_consumed: Optional[Any]=None

    class Config:
        from_attributes = True



class PutFoodEntriesId(BaseModel):
    id: Any = Field(...)
    user_id: Optional[Any]=None
    entry_date_dt: Optional[str]=None
    meal_type: Optional[str]=None
    recipe_id: Optional[Any]=None
    calories_consumed: Optional[Any]=None

    class Config:
        from_attributes = True



class PostRecipes(BaseModel):
    user_id: Optional[Any]=None
    name: Optional[str]=None
    instructions: Optional[str]=None
    total_calories: Optional[Any]=None
    macros_json: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Any = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    caloric_target: Optional[Any]=None
    macro_split_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecipesId(BaseModel):
    id: Any = Field(...)
    user_id: Optional[Any]=None
    name: Optional[str]=None
    instructions: Optional[str]=None
    total_calories: Optional[Any]=None
    macros_json: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password_hash: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password_hash: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_food_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipesIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoodEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_food_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
