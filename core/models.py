from datetime import datetime
from typing import Optional

from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship

from .db import Base


class Topic(Base):
	__tablename__ = "topics"

	id = Column(Integer, primary_key=True, index=True)
	title = Column(String(255), nullable=False)
	summary = Column(Text, nullable=True)
	source_url = Column(String(1024), nullable=True)
	created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

	briefs = relationship("Brief", back_populates="topic", cascade="all, delete-orphan")


class Brief(Base):
	__tablename__ = "briefs"

	id = Column(Integer, primary_key=True, index=True)
	topic_id = Column(Integer, ForeignKey("topics.id", ondelete="CASCADE"), nullable=False, index=True)
	content = Column(Text, nullable=False)
	created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

	topic = relationship("Topic", back_populates="briefs")
	posts = relationship("Post", back_populates="brief", cascade="all, delete-orphan")


class Asset(Base):
	__tablename__ = "assets"

	id = Column(Integer, primary_key=True, index=True)
	type = Column(String(50), nullable=False)  # image, video
	url = Column(String(1024), nullable=False)
	format = Column(String(20), nullable=True)  # 1x1, 4x5, 16x9
	asset_metadata = Column(JSON, nullable=True)
	created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

	posts = relationship("Post", back_populates="asset")


class Post(Base):
	__tablename__ = "posts"

	id = Column(Integer, primary_key=True, index=True)
	network = Column(String(50), nullable=False)  # linkedin, facebook, instagram
	text = Column(Text, nullable=False)
	status = Column(String(50), default="draft", nullable=False)  # draft, approved, scheduled, published, failed
	scheduled_at = Column(DateTime, nullable=True)
	published_at = Column(DateTime, nullable=True)
	external_id = Column(String(255), nullable=True)
	error_message = Column(Text, nullable=True)
	created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

	brief_id = Column(Integer, ForeignKey("briefs.id", ondelete="SET NULL"), nullable=True)
	asset_id = Column(Integer, ForeignKey("assets.id", ondelete="SET NULL"), nullable=True)

	brief = relationship("Brief", back_populates="posts")
	asset = relationship("Asset", back_populates="posts")
	metrics = relationship("Metric", back_populates="post", cascade="all, delete-orphan")


class Metric(Base):
	__tablename__ = "metrics"

	id = Column(Integer, primary_key=True, index=True)
	post_id = Column(Integer, ForeignKey("posts.id", ondelete="CASCADE"), nullable=False, index=True)
	impressions = Column(Integer, default=0, nullable=False)
	engagement = Column(Integer, default=0, nullable=False)
	ctr = Column(String(50), nullable=True)  # armazenar como string para simplicidade
	captured_at = Column(DateTime, default=datetime.utcnow, nullable=False)

	post = relationship("Post", back_populates="metrics")


class BrandGuideline(Base):
	__tablename__ = "brand_guidelines"

	id = Column(Integer, primary_key=True, index=True)
	name = Column(String(255), nullable=False)
	rules = Column(JSON, nullable=True)
	created_at = Column(DateTime, default=datetime.utcnow, nullable=False)


class Prompt(Base):
	__tablename__ = "prompts"

	id = Column(Integer, primary_key=True, index=True)
	key = Column(String(255), unique=True, nullable=False)
	template = Column(Text, nullable=False)
	created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
