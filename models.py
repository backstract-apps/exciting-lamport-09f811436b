from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text as text_sql, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Acquisitions(Base):
    __tablename__ = "acquisitions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    product_id = Column(Integer)
    price_paid = Column(Float)
    license_key = Column(String, nullable=True)
    acquired_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class CartItems(Base):
    __tablename__ = "cart_items"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    product_id = Column(Integer)
    added_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class CollectionProducts(Base):
    __tablename__ = "collection_products"

    id = Column(Integer, primary_key=True, autoincrement=True)
    collection_id = Column(Integer)
    product_id = Column(Integer)
    display_order = Column(Integer)
    added_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Collections(Base):
    __tablename__ = "collections"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    slug = Column(String)
    description = Column(String, nullable=True)
    is_featured = Column(Integer)
    display_order = Column(Integer)
    cover_image_url = Column(String, nullable=True)
    created_by_id = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class ProductVersionHistory(Base):
    __tablename__ = "product_version_history"

    id = Column(Integer, primary_key=True, autoincrement=True)
    product_id = Column(Integer)
    version = Column(String)
    changelog = Column(String, nullable=True)
    released_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Products(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, autoincrement=True)
    publisher_id = Column(Integer)
    title = Column(String)
    slug = Column(String)
    short_description = Column(String, nullable=True)
    description = Column(String)
    category = Column(String)
    price = Column(Float)
    currency = Column(String)
    status = Column(String)
    version = Column(String, nullable=True)
    thumbnail_url = Column(String, nullable=True)
    tags = Column(String, nullable=True)
    media_urls = Column(String, nullable=True)
    system_requirements = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class ReviewHelpfulnessVotes(Base):
    __tablename__ = "review_helpfulness_votes"

    id = Column(Integer, primary_key=True, autoincrement=True)
    review_id = Column(Integer)
    user_id = Column(Integer)
    is_helpful = Column(Integer)
    voted_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Reviews(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    product_id = Column(Integer)
    rating = Column(Integer)
    title = Column(String, nullable=True)
    body = Column(String, nullable=True)
    helpful_votes = Column(Integer)
    is_verified_purchase = Column(Integer)
    is_flagged = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class UserProfiles(Base):
    __tablename__ = "user_profiles"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    display_name = Column(String, nullable=True)
    avatar_url = Column(String, nullable=True)
    role = Column(String)
    bio = Column(String, nullable=True)
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String)
    password = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


