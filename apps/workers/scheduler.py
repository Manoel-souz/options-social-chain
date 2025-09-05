from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
import asyncio
from datetime import datetime

from sqlalchemy.orm import Session
from sqlalchemy import select

from core.logging import logger
from core.db import SessionLocal
from core.models import Post, Metric
from agents.publisher import PublisherAgent


async def publish_scheduled_posts():
	logger.info("Verificando posts agendados...")
	with SessionLocal() as db:  # type: Session
		posts = db.execute(
			select(Post).where(Post.status == "scheduled", Post.scheduled_at <= datetime.utcnow())
		).scalars().all()
		for post in posts:
			try:
				result = PublisherAgent().publish({"network": post.network, "text": post.text})
				post.status = "published"
				post.published_at = datetime.utcnow()
				post.external_id = result.get("id") or result.get("status")
				logger.info("Publicado post %s em %s", post.id, post.network)
			except Exception as e:  # noqa
				post.status = "failed"
				post.error_message = str(e)
			db.commit()


async def collect_metrics_job():
	logger.info("Coletando métricas...")
	with SessionLocal() as db:
		published = db.execute(select(Post).where(Post.status == "published")).scalars().all()
		for post in published:
			metric = Metric(post_id=post.id, impressions=0, engagement=0, ctr="0.0")
			db.add(metric)
		db.commit()


def start_scheduler():
	scheduler = AsyncIOScheduler()
	scheduler.add_job(publish_scheduled_posts, CronTrigger(minute="*/1"), id="publish_scheduled")
	scheduler.add_job(collect_metrics_job, CronTrigger(minute="*/10"), id="collect_metrics")
	scheduler.start()
	logger.info("Scheduler iniciado")


if __name__ == "__main__":
	async def main():
		start_scheduler()
		try:
			while True:
				await asyncio.sleep(1)
		except (KeyboardInterrupt, SystemExit):
			logger.info("Scheduler finalizado")
	
	asyncio.run(main())
