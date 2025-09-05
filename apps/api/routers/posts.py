from datetime import datetime
from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from core.db import get_db
from core.logging import logger
from core.models import Topic, Brief, Asset, Post
from agents.creator import CreatorAgent
from agents.image_maker import ImageMakerAgent
from agents.publisher import PublisherAgent

router = APIRouter(prefix="/posts", tags=["posts"])


@router.post("/generate")
def generate_posts(topic: str, db: Session = Depends(get_db)) -> List[dict]:
	creator = CreatorAgent()
	image_maker = ImageMakerAgent()

	topic_obj = Topic(title=topic, summary=f"Auto: {topic}")
	db.add(topic_obj)
	db.flush()

	brief = Brief(topic_id=topic_obj.id, content=f"Brief para {topic}")
	db.add(brief)
	db.flush()

	copies = creator.generate_social_copies(brief.content)
	images = image_maker.generate_images(brief.content)

	created = []
	for network, text in copies.items():
		# escolher um formato básico
		format_key = "1x1" if network == "instagram" else ("16x9" if network == "linkedin" else "4x5")
		image_url = images.get(format_key)
		asset = Asset(type="image", url=image_url or "https://example.com/placeholder.jpg", format=format_key)
		db.add(asset)
		db.flush()

		post = Post(network=network, text=text, status="draft", brief_id=brief.id, asset_id=asset.id)
		db.add(post)
		db.flush()
		created.append({"id": post.id, "network": network, "asset": asset.url})

	db.commit()
	logger.info("%d posts gerados para o tópico '%s'", len(created), topic)
	return created


@router.post("/{post_id}/schedule")
def schedule_post(post_id: int, when: datetime, db: Session = Depends(get_db)) -> dict:
	post = db.get(Post, post_id)
	if not post:
		raise HTTPException(status_code=404, detail="Post não encontrado")
	post.scheduled_at = when
	post.status = "scheduled"
	db.commit()
	return {"id": post.id, "scheduled_at": post.scheduled_at}


@router.post("/{post_id}/publish")
def publish_post(post_id: int, db: Session = Depends(get_db)) -> dict:
	post = db.get(Post, post_id)
	if not post:
		raise HTTPException(status_code=404, detail="Post não encontrado")
	publisher = PublisherAgent()
	result = publisher.publish({"network": post.network, "text": post.text})
	post.published_at = datetime.utcnow()
	post.status = "published"
	post.external_id = result.get("id") or result.get("status")
	db.commit()
	return {"id": post.id, "published_at": post.published_at, "external_id": post.external_id}
