from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Acquisitions(BaseModel):
    user_id: int
    product_id: int
    price_paid: float
    license_key: Optional[str]=None
    acquired_at_dt: Optional[Any]=None


class ReadAcquisitions(BaseModel):
    user_id: int
    product_id: int
    price_paid: float
    license_key: Optional[str]=None
    acquired_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class CartItems(BaseModel):
    user_id: int
    product_id: int
    added_at_dt: Optional[Any]=None


class ReadCartItems(BaseModel):
    user_id: int
    product_id: int
    added_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class CollectionProducts(BaseModel):
    collection_id: int
    product_id: int
    display_order: int
    added_at_dt: Optional[Any]=None


class ReadCollectionProducts(BaseModel):
    collection_id: int
    product_id: int
    display_order: int
    added_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Collections(BaseModel):
    name: str
    slug: str
    description: Optional[str]=None
    is_featured: int
    display_order: int
    cover_image_url: Optional[str]=None
    created_by_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadCollections(BaseModel):
    name: str
    slug: str
    description: Optional[str]=None
    is_featured: int
    display_order: int
    cover_image_url: Optional[str]=None
    created_by_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ProductVersionHistory(BaseModel):
    product_id: int
    version: str
    changelog: Optional[str]=None
    released_at_dt: Optional[Any]=None


class ReadProductVersionHistory(BaseModel):
    product_id: int
    version: str
    changelog: Optional[str]=None
    released_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    publisher_id: int
    title: str
    slug: str
    short_description: Optional[str]=None
    description: str
    category: str
    price: float
    currency: str
    status: str
    version: Optional[str]=None
    thumbnail_url: Optional[str]=None
    tags: Optional[str]=None
    media_urls: Optional[str]=None
    system_requirements: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadProducts(BaseModel):
    publisher_id: int
    title: str
    slug: str
    short_description: Optional[str]=None
    description: str
    category: str
    price: float
    currency: str
    status: str
    version: Optional[str]=None
    thumbnail_url: Optional[str]=None
    tags: Optional[str]=None
    media_urls: Optional[str]=None
    system_requirements: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ReviewHelpfulnessVotes(BaseModel):
    review_id: int
    user_id: int
    is_helpful: int
    voted_at_dt: Optional[Any]=None


class ReadReviewHelpfulnessVotes(BaseModel):
    review_id: int
    user_id: int
    is_helpful: int
    voted_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Reviews(BaseModel):
    user_id: int
    product_id: int
    rating: int
    title: Optional[str]=None
    body: Optional[str]=None
    helpful_votes: int
    is_verified_purchase: int
    is_flagged: int
    created_at_dt: Optional[Any]=None


class ReadReviews(BaseModel):
    user_id: int
    product_id: int
    rating: int
    title: Optional[str]=None
    body: Optional[str]=None
    helpful_votes: int
    is_verified_purchase: int
    is_flagged: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: int
    display_name: Optional[str]=None
    avatar_url: Optional[str]=None
    role: str
    bio: Optional[str]=None
    updated_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: int
    display_name: Optional[str]=None
    avatar_url: Optional[str]=None
    role: str
    bio: Optional[str]=None
    updated_at_dt: Optional[Any]=None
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




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostProducts(BaseModel):
    publisher_id: int = Field(...)
    title: str = Field(..., max_length=255)
    slug: str = Field(..., max_length=255)
    short_description: Optional[str]=None
    description: str = Field(..., max_length=100)
    category: str = Field(..., max_length=100)
    price: Any = Field(...)
    currency: str = Field(..., max_length=10)
    status: str = Field(..., max_length=20)
    version: Optional[str]=None
    thumbnail_url: Optional[str]=None
    tags: Optional[str]=None
    media_urls: Optional[str]=None
    system_requirements: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductsId(BaseModel):
    id: str = Field(..., max_length=100)
    publisher_id: int = Field(...)
    title: str = Field(..., max_length=255)
    slug: str = Field(..., max_length=255)
    short_description: Optional[str]=None
    description: str = Field(..., max_length=100)
    category: str = Field(..., max_length=100)
    price: Any = Field(...)
    currency: str = Field(..., max_length=10)
    status: str = Field(..., max_length=20)
    version: Optional[str]=None
    thumbnail_url: Optional[str]=None
    tags: Optional[str]=None
    media_urls: Optional[str]=None
    system_requirements: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReviewHelpfulnessVotes(BaseModel):
    review_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    is_helpful: Union[int, float] = Field(...)
    voted_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReviewHelpfulnessVotesId(BaseModel):
    id: str = Field(..., max_length=100)
    review_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    is_helpful: Union[int, float] = Field(...)
    voted_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserProfiles(BaseModel):
    user_id: Union[int, float] = Field(...)
    display_name: Optional[str]=None
    avatar_url: Optional[str]=None
    role: str = Field(..., max_length=20)
    bio: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    display_name: Optional[str]=None
    avatar_url: Optional[str]=None
    role: str = Field(..., max_length=20)
    bio: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAcquisitions(BaseModel):
    user_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    price_paid: Any = Field(...)
    license_key: Optional[str]=None
    acquired_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAcquisitionsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    price_paid: Any = Field(...)
    license_key: Optional[str]=None
    acquired_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCollections(BaseModel):
    name: str = Field(..., max_length=255)
    slug: str = Field(..., max_length=255)
    description: Optional[str]=None
    is_featured: Union[int, float] = Field(...)
    display_order: Union[int, float] = Field(...)
    cover_image_url: Optional[str]=None
    created_by_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCollectionsId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=255)
    slug: str = Field(..., max_length=255)
    description: Optional[str]=None
    is_featured: Union[int, float] = Field(...)
    display_order: Union[int, float] = Field(...)
    cover_image_url: Optional[str]=None
    created_by_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProductVersionHistory(BaseModel):
    product_id: Union[int, float] = Field(...)
    version: str = Field(..., max_length=50)
    changelog: Optional[str]=None
    released_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductVersionHistoryId(BaseModel):
    id: str = Field(..., max_length=100)
    product_id: Union[int, float] = Field(...)
    version: str = Field(..., max_length=50)
    changelog: Optional[str]=None
    released_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReviews(BaseModel):
    user_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    rating: Union[int, float] = Field(...)
    title: Optional[str]=None
    body: Optional[str]=None
    helpful_votes: Union[int, float] = Field(...)
    is_verified_purchase: Union[int, float] = Field(...)
    is_flagged: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReviewsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    rating: Union[int, float] = Field(...)
    title: Optional[str]=None
    body: Optional[str]=None
    helpful_votes: Union[int, float] = Field(...)
    is_verified_purchase: Union[int, float] = Field(...)
    is_flagged: Union[int, float] = Field(...)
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



class PostCollectionProducts(BaseModel):
    collection_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    display_order: Union[int, float] = Field(...)
    added_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCollectionProductsId(BaseModel):
    id: str = Field(..., max_length=100)
    collection_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    display_order: Union[int, float] = Field(...)
    added_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCartItems(BaseModel):
    user_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    added_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCartItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    added_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReviewHelpfulnessVotesIdQueryParams(BaseModel):
    """Query parameter validation for get_review_helpfulness_votes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReviewHelpfulnessVotesIdQueryParams(BaseModel):
    """Query parameter validation for delete_review_helpfulness_votes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAcquisitionsIdQueryParams(BaseModel):
    """Query parameter validation for get_acquisitions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAcquisitionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_acquisitions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCollectionsIdQueryParams(BaseModel):
    """Query parameter validation for get_collections_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCollectionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_collections_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductVersionHistoryIdQueryParams(BaseModel):
    """Query parameter validation for get_product_version_history_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductVersionHistoryIdQueryParams(BaseModel):
    """Query parameter validation for delete_product_version_history_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReviewsIdQueryParams(BaseModel):
    """Query parameter validation for get_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReviewsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reviews_id"""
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


class GetCollectionProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_collection_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCollectionProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_collection_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCartItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_cart_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCartItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_cart_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
