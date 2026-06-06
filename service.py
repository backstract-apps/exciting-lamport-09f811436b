from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from loguru import logger
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse, StreamingResponse
import models, schemas
import boto3
import jwt
from datetime import datetime, timezone, date, time
import requests
import math
import os
import json
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from agents import (
    Agent,
    Runner,
    RunConfig,
    ModelSettings,
    InputGuardrail,
    OutputGuardrail,
)
import agent_session_store as store


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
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


class SessionStoreAdapter:

    def load_session(self, session_id: str) -> dict:
        return store.load_session_memory(session_id)

    def save_session(self, session_id: str, data: dict) -> None:
        store.save_session_memory(session_id, data)


_memory_adapter = SessionStoreAdapter()


async def agent_create_session(body: str):
    """Start a new chat session."""
    meta = store.create_session(title=body, session_id=body)
    return meta


async def agent_get_history(session_id: str):
    """Return the human-readable message history for a session."""
    if not store.get_session(session_id):
        raise HTTPException(404, "Session not found")
    messages = store.get_chat_history(session_id)
    return {"session_id": session_id, "messages": messages}


async def _agent_generate_title(
    first_message: str, run_config: RunConfig, agent: Agent
) -> str:
    """Ask the LLM for a short 4-word session title from the first user message."""
    try:
        result = await asyncio.wait_for(
            Runner.run(
                agent,
                f"Give a 4-word title (no quotes, no punctuation) that summarises this message: {first_message[:300]}",
                run_config=run_config,
            ),
            timeout=15,
        )
        title = str(result.final_output).strip()[:60]
        return title if title else first_message[:40]
    except Exception:
        return first_message[:40]


async def get_review_helpfulness_votes(
    request: Request,
    db: Session,
):

    query = db.query(models.ReviewHelpfulnessVotes)

    review_helpfulness_votes_all = query.all()
    review_helpfulness_votes_all = (
        [new_data.to_dict() for new_data in review_helpfulness_votes_all]
        if review_helpfulness_votes_all
        else review_helpfulness_votes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"review_helpfulness_votes_all": review_helpfulness_votes_all},
    }
    return res


async def get_user_profiles(
    request: Request,
    db: Session,
):

    query = db.query(models.UserProfiles)

    user_profiles_all = query.all()
    user_profiles_all = (
        [new_data.to_dict() for new_data in user_profiles_all]
        if user_profiles_all
        else user_profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_all": user_profiles_all},
    }
    return res


async def get_acquisitions(
    request: Request,
    db: Session,
):

    query = db.query(models.Acquisitions)

    acquisitions_all = query.all()
    acquisitions_all = (
        [new_data.to_dict() for new_data in acquisitions_all]
        if acquisitions_all
        else acquisitions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"acquisitions_all": acquisitions_all},
    }
    return res


async def get_product_version_history(
    request: Request,
    db: Session,
):

    query = db.query(models.ProductVersionHistory)

    product_version_history_all = query.all()
    product_version_history_all = (
        [new_data.to_dict() for new_data in product_version_history_all]
        if product_version_history_all
        else product_version_history_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_version_history_all": product_version_history_all},
    }
    return res


async def get_reviews(
    request: Request,
    db: Session,
):

    query = db.query(models.Reviews)

    reviews_all = query.all()
    reviews_all = (
        [new_data.to_dict() for new_data in reviews_all] if reviews_all else reviews_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_all": reviews_all},
    }
    return res


async def get_users(
    request: Request,
    db: Session,
):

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


async def get_collection_products(
    request: Request,
    db: Session,
):

    query = db.query(models.CollectionProducts)

    collection_products_all = query.all()
    collection_products_all = (
        [new_data.to_dict() for new_data in collection_products_all]
        if collection_products_all
        else collection_products_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collection_products_all": collection_products_all},
    }
    return res


async def get_cart_items(
    request: Request,
    db: Session,
):

    query = db.query(models.CartItems)

    cart_items_all = query.all()
    cart_items_all = (
        [new_data.to_dict() for new_data in cart_items_all]
        if cart_items_all
        else cart_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cart_items_all": cart_items_all},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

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

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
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

    import jwt
    from datetime import timezone

    secret_key = """EcHgPqaYdNZyIaDVa3vBf_BeZP-DobXichm0Bs_C6wg="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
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


async def get_products(
    request: Request,
    db: Session,
):

    query = db.query(models.Products)

    products_all = query.all()
    products_all = (
        [new_data.to_dict() for new_data in products_all]
        if products_all
        else products_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_all": products_all},
    }
    return res


async def get_collections(
    request: Request,
    db: Session,
):

    query = db.query(models.Collections)

    collections_all = query.all()
    collections_all = (
        [new_data.to_dict() for new_data in collections_all]
        if collections_all
        else collections_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collections_all": collections_all},
    }
    return res


async def get_products_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))

    products_one = query.first()

    products_one = (
        (
            products_one.to_dict()
            if hasattr(products_one, "to_dict")
            else vars(products_one)
        )
        if products_one
        else products_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_one": products_one},
    }
    return res


async def post_products(
    request: Request,
    db: Session,
    raw_data: schemas.PostProducts,
):
    publisher_id: Union[int, float] = raw_data.publisher_id
    title: str = raw_data.title
    slug: str = raw_data.slug
    short_description: str = raw_data.short_description
    description: str = raw_data.description
    category: str = raw_data.category
    price: float = raw_data.price
    currency: str = raw_data.currency
    status: str = raw_data.status
    version: str = raw_data.version
    thumbnail_url: str = raw_data.thumbnail_url
    tags: str = raw_data.tags
    media_urls: str = raw_data.media_urls
    system_requirements: str = raw_data.system_requirements
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "slug": slug,
        "tags": tags,
        "price": price,
        "title": title,
        "status": status,
        "version": version,
        "category": category,
        "currency": currency,
        "media_urls": media_urls,
        "description": description,
        "publisher_id": publisher_id,
        "created_at_dt": created_at_dt,
        "thumbnail_url": thumbnail_url,
        "updated_at_dt": updated_at_dt,
        "short_description": short_description,
        "system_requirements": system_requirements,
    }
    new_products = models.Products(**record_to_be_added)
    db.add(new_products)
    db.commit()
    db.refresh(new_products)
    products_inserted_record = new_products.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_inserted_record": products_inserted_record},
    }
    return res


async def put_products_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProductsId,
):
    id: str = raw_data.id
    publisher_id: Union[int, float] = raw_data.publisher_id
    title: str = raw_data.title
    slug: str = raw_data.slug
    short_description: str = raw_data.short_description
    description: str = raw_data.description
    category: str = raw_data.category
    price: float = raw_data.price
    currency: str = raw_data.currency
    status: str = raw_data.status
    version: str = raw_data.version
    thumbnail_url: str = raw_data.thumbnail_url
    tags: str = raw_data.tags
    media_urls: str = raw_data.media_urls
    system_requirements: str = raw_data.system_requirements
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))
    products_edited_record = query.first()

    if products_edited_record:
        for key, value in {
            "id": id,
            "slug": slug,
            "tags": tags,
            "price": price,
            "title": title,
            "status": status,
            "version": version,
            "category": category,
            "currency": currency,
            "media_urls": media_urls,
            "description": description,
            "publisher_id": publisher_id,
            "created_at_dt": created_at_dt,
            "thumbnail_url": thumbnail_url,
            "updated_at_dt": updated_at_dt,
            "short_description": short_description,
            "system_requirements": system_requirements,
        }.items():
            setattr(products_edited_record, key, value)

        db.commit()

        db.refresh(products_edited_record)

        products_edited_record = (
            products_edited_record.to_dict()
            if hasattr(products_edited_record, "to_dict")
            else vars(products_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_edited_record": products_edited_record},
    }
    return res


async def delete_products_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        products_deleted = record_to_delete.to_dict()
    else:
        products_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_deleted": products_deleted},
    }
    return res


async def get_review_helpfulness_votes_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ReviewHelpfulnessVotes)
    query = query.filter(and_(models.ReviewHelpfulnessVotes.id == id))

    review_helpfulness_votes_one = query.first()

    review_helpfulness_votes_one = (
        (
            review_helpfulness_votes_one.to_dict()
            if hasattr(review_helpfulness_votes_one, "to_dict")
            else vars(review_helpfulness_votes_one)
        )
        if review_helpfulness_votes_one
        else review_helpfulness_votes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"review_helpfulness_votes_one": review_helpfulness_votes_one},
    }
    return res


async def post_review_helpfulness_votes(
    request: Request,
    db: Session,
    raw_data: schemas.PostReviewHelpfulnessVotes,
):
    review_id: Union[int, float] = raw_data.review_id
    user_id: Union[int, float] = raw_data.user_id
    is_helpful: Union[int, float] = raw_data.is_helpful
    voted_at_dt: str = convert_to_datetime(raw_data.voted_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "review_id": review_id,
        "is_helpful": is_helpful,
        "voted_at_dt": voted_at_dt,
    }
    new_review_helpfulness_votes = models.ReviewHelpfulnessVotes(**record_to_be_added)
    db.add(new_review_helpfulness_votes)
    db.commit()
    db.refresh(new_review_helpfulness_votes)
    review_helpfulness_votes_inserted_record = new_review_helpfulness_votes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "review_helpfulness_votes_inserted_record": review_helpfulness_votes_inserted_record
        },
    }
    return res


async def put_review_helpfulness_votes_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutReviewHelpfulnessVotesId,
):
    id: str = raw_data.id
    review_id: Union[int, float] = raw_data.review_id
    user_id: Union[int, float] = raw_data.user_id
    is_helpful: Union[int, float] = raw_data.is_helpful
    voted_at_dt: str = convert_to_datetime(raw_data.voted_at_dt)

    query = db.query(models.ReviewHelpfulnessVotes)
    query = query.filter(and_(models.ReviewHelpfulnessVotes.id == id))
    review_helpfulness_votes_edited_record = query.first()

    if review_helpfulness_votes_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "review_id": review_id,
            "is_helpful": is_helpful,
            "voted_at_dt": voted_at_dt,
        }.items():
            setattr(review_helpfulness_votes_edited_record, key, value)

        db.commit()

        db.refresh(review_helpfulness_votes_edited_record)

        review_helpfulness_votes_edited_record = (
            review_helpfulness_votes_edited_record.to_dict()
            if hasattr(review_helpfulness_votes_edited_record, "to_dict")
            else vars(review_helpfulness_votes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "review_helpfulness_votes_edited_record": review_helpfulness_votes_edited_record
        },
    }
    return res


async def delete_review_helpfulness_votes_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ReviewHelpfulnessVotes)
    query = query.filter(and_(models.ReviewHelpfulnessVotes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        review_helpfulness_votes_deleted = record_to_delete.to_dict()
    else:
        review_helpfulness_votes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"review_helpfulness_votes_deleted": review_helpfulness_votes_deleted},
    }
    return res


async def get_user_profiles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserProfiles)
    query = query.filter(and_(models.UserProfiles.id == id))

    user_profiles_one = query.first()

    user_profiles_one = (
        (
            user_profiles_one.to_dict()
            if hasattr(user_profiles_one, "to_dict")
            else vars(user_profiles_one)
        )
        if user_profiles_one
        else user_profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_one": user_profiles_one},
    }
    return res


async def post_user_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostUserProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    display_name: str = raw_data.display_name
    avatar_url: str = raw_data.avatar_url
    role: str = raw_data.role
    bio: str = raw_data.bio
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "bio": bio,
        "role": role,
        "user_id": user_id,
        "avatar_url": avatar_url,
        "display_name": display_name,
        "updated_at_dt": updated_at_dt,
    }
    new_user_profiles = models.UserProfiles(**record_to_be_added)
    db.add(new_user_profiles)
    db.commit()
    db.refresh(new_user_profiles)
    user_profiles_inserted_record = new_user_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_inserted_record": user_profiles_inserted_record},
    }
    return res


async def put_user_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUserProfilesId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    display_name: str = raw_data.display_name
    avatar_url: str = raw_data.avatar_url
    role: str = raw_data.role
    bio: str = raw_data.bio
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.UserProfiles)
    query = query.filter(and_(models.UserProfiles.id == id))
    user_profiles_edited_record = query.first()

    if user_profiles_edited_record:
        for key, value in {
            "id": id,
            "bio": bio,
            "role": role,
            "user_id": user_id,
            "avatar_url": avatar_url,
            "display_name": display_name,
            "updated_at_dt": updated_at_dt,
        }.items():
            setattr(user_profiles_edited_record, key, value)

        db.commit()

        db.refresh(user_profiles_edited_record)

        user_profiles_edited_record = (
            user_profiles_edited_record.to_dict()
            if hasattr(user_profiles_edited_record, "to_dict")
            else vars(user_profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_edited_record": user_profiles_edited_record},
    }
    return res


async def delete_user_profiles_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.UserProfiles)
    query = query.filter(and_(models.UserProfiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_profiles_deleted = record_to_delete.to_dict()
    else:
        user_profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_profiles_deleted": user_profiles_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request,
    db: Session,
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJhc2hpc2gucGF0ZWwxODBAZ21haWwuY29tIiwgInVzZXJfaWQiOiAiMmE2ZDAyNWE3OGEzNDU3Mjk3NGQzYjcwNTE0NDYyYzIiLCAib3JnX2lkIjogIk5BIiwgInN0YXRlIjogInNpZ251cCIsICJyb2xlX25hbWUiOiAiTkEiLCAicm9sZV9pZCI6ICJOQSIsICJwbGFuX2lkIjogIjEwMSIsICJhY2NvdW50X3ZlcmlmaWVkIjogIjEiLCAiYWNjb3VudF9zdGF0dXMiOiAiMCIsICJ1c2VyX25hbWUiOiAiQXNoaXNoUGF0ZWwiLCAic2lnbnVwX3F1ZXN0aW9uIjogMCwgInRva2VuX2xpbWl0IjogbnVsbCwgInRva2VuX3R5cGUiOiAiYWNjZXNzIiwgImV4cCI6IDE3ODEzNTE1MTMsICJleHBpcnlfdGltZSI6IDE3ODEzNTE1MTN9Nud3GtR6kkRQenlH2vzUu2xxogaag92NIv-XyLcdRnBET2H31rKFe4x8gEBro0gMpqD8Wn_Xk9ZP24ivSLtKBw",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_f5e44b2667f94c60a75bcb9df787dda3",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_acquisitions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Acquisitions)
    query = query.filter(and_(models.Acquisitions.id == id))

    acquisitions_one = query.first()

    acquisitions_one = (
        (
            acquisitions_one.to_dict()
            if hasattr(acquisitions_one, "to_dict")
            else vars(acquisitions_one)
        )
        if acquisitions_one
        else acquisitions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"acquisitions_one": acquisitions_one},
    }
    return res


async def post_acquisitions(
    request: Request,
    db: Session,
    raw_data: schemas.PostAcquisitions,
):
    user_id: Union[int, float] = raw_data.user_id
    product_id: Union[int, float] = raw_data.product_id
    price_paid: float = raw_data.price_paid
    license_key: str = raw_data.license_key
    acquired_at_dt: str = convert_to_datetime(raw_data.acquired_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "price_paid": price_paid,
        "product_id": product_id,
        "license_key": license_key,
        "acquired_at_dt": acquired_at_dt,
    }
    new_acquisitions = models.Acquisitions(**record_to_be_added)
    db.add(new_acquisitions)
    db.commit()
    db.refresh(new_acquisitions)
    acquisitions_inserted_record = new_acquisitions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"acquisitions_inserted_record": acquisitions_inserted_record},
    }
    return res


async def put_acquisitions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAcquisitionsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    product_id: Union[int, float] = raw_data.product_id
    price_paid: float = raw_data.price_paid
    license_key: str = raw_data.license_key
    acquired_at_dt: str = convert_to_datetime(raw_data.acquired_at_dt)

    query = db.query(models.Acquisitions)
    query = query.filter(and_(models.Acquisitions.id == id))
    acquisitions_edited_record = query.first()

    if acquisitions_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "price_paid": price_paid,
            "product_id": product_id,
            "license_key": license_key,
            "acquired_at_dt": acquired_at_dt,
        }.items():
            setattr(acquisitions_edited_record, key, value)

        db.commit()

        db.refresh(acquisitions_edited_record)

        acquisitions_edited_record = (
            acquisitions_edited_record.to_dict()
            if hasattr(acquisitions_edited_record, "to_dict")
            else vars(acquisitions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"acquisitions_edited_record": acquisitions_edited_record},
    }
    return res


async def delete_acquisitions_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Acquisitions)
    query = query.filter(and_(models.Acquisitions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        acquisitions_deleted = record_to_delete.to_dict()
    else:
        acquisitions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"acquisitions_deleted": acquisitions_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(
    request: Request,
    db: Session,
):

    # get auth header

    try:
        auth_header = request.headers.get("authorization")
        auth_header = (
            auth_header[7:]
            if auth_header and auth_header.lower().startswith("bearer ")
            else auth_header
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """EcHgPqaYdNZyIaDVa3vBf_BeZP-DobXichm0Bs_C6wg=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res


async def get_collections_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Collections)
    query = query.filter(and_(models.Collections.id == id))

    collections_one = query.first()

    collections_one = (
        (
            collections_one.to_dict()
            if hasattr(collections_one, "to_dict")
            else vars(collections_one)
        )
        if collections_one
        else collections_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collections_one": collections_one},
    }
    return res


async def post_collections(
    request: Request,
    db: Session,
    raw_data: schemas.PostCollections,
):
    name: str = raw_data.name
    slug: str = raw_data.slug
    description: str = raw_data.description
    is_featured: Union[int, float] = raw_data.is_featured
    display_order: Union[int, float] = raw_data.display_order
    cover_image_url: str = raw_data.cover_image_url
    created_by_id: Union[int, float] = raw_data.created_by_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    record_to_be_added = {
        "name": name,
        "slug": slug,
        "description": description,
        "is_featured": is_featured,
        "created_at_dt": created_at_dt,
        "created_by_id": created_by_id,
        "display_order": display_order,
        "updated_at_dt": updated_at_dt,
        "cover_image_url": cover_image_url,
    }
    new_collections = models.Collections(**record_to_be_added)
    db.add(new_collections)
    db.commit()
    db.refresh(new_collections)
    collections_inserted_record = new_collections.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collections_inserted_record": collections_inserted_record},
    }
    return res


async def put_collections_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCollectionsId,
):
    id: str = raw_data.id
    name: str = raw_data.name
    slug: str = raw_data.slug
    description: str = raw_data.description
    is_featured: Union[int, float] = raw_data.is_featured
    display_order: Union[int, float] = raw_data.display_order
    cover_image_url: str = raw_data.cover_image_url
    created_by_id: Union[int, float] = raw_data.created_by_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)
    updated_at_dt: str = convert_to_datetime(raw_data.updated_at_dt)

    query = db.query(models.Collections)
    query = query.filter(and_(models.Collections.id == id))
    collections_edited_record = query.first()

    if collections_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "slug": slug,
            "description": description,
            "is_featured": is_featured,
            "created_at_dt": created_at_dt,
            "created_by_id": created_by_id,
            "display_order": display_order,
            "updated_at_dt": updated_at_dt,
            "cover_image_url": cover_image_url,
        }.items():
            setattr(collections_edited_record, key, value)

        db.commit()

        db.refresh(collections_edited_record)

        collections_edited_record = (
            collections_edited_record.to_dict()
            if hasattr(collections_edited_record, "to_dict")
            else vars(collections_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collections_edited_record": collections_edited_record},
    }
    return res


async def delete_collections_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Collections)
    query = query.filter(and_(models.Collections.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        collections_deleted = record_to_delete.to_dict()
    else:
        collections_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collections_deleted": collections_deleted},
    }
    return res


async def get_product_version_history_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ProductVersionHistory)
    query = query.filter(and_(models.ProductVersionHistory.id == id))

    product_version_history_one = query.first()

    product_version_history_one = (
        (
            product_version_history_one.to_dict()
            if hasattr(product_version_history_one, "to_dict")
            else vars(product_version_history_one)
        )
        if product_version_history_one
        else product_version_history_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_version_history_one": product_version_history_one},
    }
    return res


async def post_product_version_history(
    request: Request,
    db: Session,
    raw_data: schemas.PostProductVersionHistory,
):
    product_id: Union[int, float] = raw_data.product_id
    version: str = raw_data.version
    changelog: str = raw_data.changelog
    released_at_dt: str = convert_to_datetime(raw_data.released_at_dt)

    record_to_be_added = {
        "version": version,
        "changelog": changelog,
        "product_id": product_id,
        "released_at_dt": released_at_dt,
    }
    new_product_version_history = models.ProductVersionHistory(**record_to_be_added)
    db.add(new_product_version_history)
    db.commit()
    db.refresh(new_product_version_history)
    product_version_history_inserted_record = new_product_version_history.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "product_version_history_inserted_record": product_version_history_inserted_record
        },
    }
    return res


async def put_product_version_history_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProductVersionHistoryId,
):
    id: str = raw_data.id
    product_id: Union[int, float] = raw_data.product_id
    version: str = raw_data.version
    changelog: str = raw_data.changelog
    released_at_dt: str = convert_to_datetime(raw_data.released_at_dt)

    query = db.query(models.ProductVersionHistory)
    query = query.filter(and_(models.ProductVersionHistory.id == id))
    product_version_history_edited_record = query.first()

    if product_version_history_edited_record:
        for key, value in {
            "id": id,
            "version": version,
            "changelog": changelog,
            "product_id": product_id,
            "released_at_dt": released_at_dt,
        }.items():
            setattr(product_version_history_edited_record, key, value)

        db.commit()

        db.refresh(product_version_history_edited_record)

        product_version_history_edited_record = (
            product_version_history_edited_record.to_dict()
            if hasattr(product_version_history_edited_record, "to_dict")
            else vars(product_version_history_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "product_version_history_edited_record": product_version_history_edited_record
        },
    }
    return res


async def delete_product_version_history_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.ProductVersionHistory)
    query = query.filter(and_(models.ProductVersionHistory.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        product_version_history_deleted = record_to_delete.to_dict()
    else:
        product_version_history_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"product_version_history_deleted": product_version_history_deleted},
    }
    return res


async def get_reviews_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))

    reviews_one = query.first()

    reviews_one = (
        (
            reviews_one.to_dict()
            if hasattr(reviews_one, "to_dict")
            else vars(reviews_one)
        )
        if reviews_one
        else reviews_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_one": reviews_one},
    }
    return res


async def post_reviews(
    request: Request,
    db: Session,
    raw_data: schemas.PostReviews,
):
    user_id: Union[int, float] = raw_data.user_id
    product_id: Union[int, float] = raw_data.product_id
    rating: Union[int, float] = raw_data.rating
    title: str = raw_data.title
    body: str = raw_data.body
    helpful_votes: Union[int, float] = raw_data.helpful_votes
    is_verified_purchase: Union[int, float] = raw_data.is_verified_purchase
    is_flagged: Union[int, float] = raw_data.is_flagged
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "body": body,
        "title": title,
        "rating": rating,
        "user_id": user_id,
        "is_flagged": is_flagged,
        "product_id": product_id,
        "created_at_dt": created_at_dt,
        "helpful_votes": helpful_votes,
        "is_verified_purchase": is_verified_purchase,
    }
    new_reviews = models.Reviews(**record_to_be_added)
    db.add(new_reviews)
    db.commit()
    db.refresh(new_reviews)
    reviews_inserted_record = new_reviews.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_inserted_record": reviews_inserted_record},
    }
    return res


async def put_reviews_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutReviewsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    product_id: Union[int, float] = raw_data.product_id
    rating: Union[int, float] = raw_data.rating
    title: str = raw_data.title
    body: str = raw_data.body
    helpful_votes: Union[int, float] = raw_data.helpful_votes
    is_verified_purchase: Union[int, float] = raw_data.is_verified_purchase
    is_flagged: Union[int, float] = raw_data.is_flagged
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))
    reviews_edited_record = query.first()

    if reviews_edited_record:
        for key, value in {
            "id": id,
            "body": body,
            "title": title,
            "rating": rating,
            "user_id": user_id,
            "is_flagged": is_flagged,
            "product_id": product_id,
            "created_at_dt": created_at_dt,
            "helpful_votes": helpful_votes,
            "is_verified_purchase": is_verified_purchase,
        }.items():
            setattr(reviews_edited_record, key, value)

        db.commit()

        db.refresh(reviews_edited_record)

        reviews_edited_record = (
            reviews_edited_record.to_dict()
            if hasattr(reviews_edited_record, "to_dict")
            else vars(reviews_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_edited_record": reviews_edited_record},
    }
    return res


async def delete_reviews_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reviews_deleted = record_to_delete.to_dict()
    else:
        reviews_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_deleted": reviews_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request,
    db: Session,
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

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

    import jwt
    from datetime import timezone

    secret_key = """EcHgPqaYdNZyIaDVa3vBf_BeZP-DobXichm0Bs_C6wg="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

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


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: str = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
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
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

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


async def get_collection_products_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CollectionProducts)
    query = query.filter(and_(models.CollectionProducts.id == id))

    collection_products_one = query.first()

    collection_products_one = (
        (
            collection_products_one.to_dict()
            if hasattr(collection_products_one, "to_dict")
            else vars(collection_products_one)
        )
        if collection_products_one
        else collection_products_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collection_products_one": collection_products_one},
    }
    return res


async def post_collection_products(
    request: Request,
    db: Session,
    raw_data: schemas.PostCollectionProducts,
):
    collection_id: Union[int, float] = raw_data.collection_id
    product_id: Union[int, float] = raw_data.product_id
    display_order: Union[int, float] = raw_data.display_order
    added_at_dt: str = convert_to_datetime(raw_data.added_at_dt)

    record_to_be_added = {
        "product_id": product_id,
        "added_at_dt": added_at_dt,
        "collection_id": collection_id,
        "display_order": display_order,
    }
    new_collection_products = models.CollectionProducts(**record_to_be_added)
    db.add(new_collection_products)
    db.commit()
    db.refresh(new_collection_products)
    collection_products_inserted_record = new_collection_products.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "collection_products_inserted_record": collection_products_inserted_record
        },
    }
    return res


async def put_collection_products_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCollectionProductsId,
):
    id: str = raw_data.id
    collection_id: Union[int, float] = raw_data.collection_id
    product_id: Union[int, float] = raw_data.product_id
    display_order: Union[int, float] = raw_data.display_order
    added_at_dt: str = convert_to_datetime(raw_data.added_at_dt)

    query = db.query(models.CollectionProducts)
    query = query.filter(and_(models.CollectionProducts.id == id))
    collection_products_edited_record = query.first()

    if collection_products_edited_record:
        for key, value in {
            "id": id,
            "product_id": product_id,
            "added_at_dt": added_at_dt,
            "collection_id": collection_id,
            "display_order": display_order,
        }.items():
            setattr(collection_products_edited_record, key, value)

        db.commit()

        db.refresh(collection_products_edited_record)

        collection_products_edited_record = (
            collection_products_edited_record.to_dict()
            if hasattr(collection_products_edited_record, "to_dict")
            else vars(collection_products_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "collection_products_edited_record": collection_products_edited_record
        },
    }
    return res


async def delete_collection_products_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CollectionProducts)
    query = query.filter(and_(models.CollectionProducts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        collection_products_deleted = record_to_delete.to_dict()
    else:
        collection_products_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collection_products_deleted": collection_products_deleted},
    }
    return res


async def get_cart_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CartItems)
    query = query.filter(and_(models.CartItems.id == id))

    cart_items_one = query.first()

    cart_items_one = (
        (
            cart_items_one.to_dict()
            if hasattr(cart_items_one, "to_dict")
            else vars(cart_items_one)
        )
        if cart_items_one
        else cart_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cart_items_one": cart_items_one},
    }
    return res


async def post_cart_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostCartItems,
):
    user_id: Union[int, float] = raw_data.user_id
    product_id: Union[int, float] = raw_data.product_id
    added_at_dt: str = convert_to_datetime(raw_data.added_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "product_id": product_id,
        "added_at_dt": added_at_dt,
    }
    new_cart_items = models.CartItems(**record_to_be_added)
    db.add(new_cart_items)
    db.commit()
    db.refresh(new_cart_items)
    cart_items_inserted_record = new_cart_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cart_items_inserted_record": cart_items_inserted_record},
    }
    return res


async def put_cart_items_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCartItemsId,
):
    id: str = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    product_id: Union[int, float] = raw_data.product_id
    added_at_dt: str = convert_to_datetime(raw_data.added_at_dt)

    query = db.query(models.CartItems)
    query = query.filter(and_(models.CartItems.id == id))
    cart_items_edited_record = query.first()

    if cart_items_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "product_id": product_id,
            "added_at_dt": added_at_dt,
        }.items():
            setattr(cart_items_edited_record, key, value)

        db.commit()

        db.refresh(cart_items_edited_record)

        cart_items_edited_record = (
            cart_items_edited_record.to_dict()
            if hasattr(cart_items_edited_record, "to_dict")
            else vars(cart_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cart_items_edited_record": cart_items_edited_record},
    }
    return res


async def delete_cart_items_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.CartItems)
    query = query.filter(and_(models.CartItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        cart_items_deleted = record_to_delete.to_dict()
    else:
        cart_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"cart_items_deleted": cart_items_deleted},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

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

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
