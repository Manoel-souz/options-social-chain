from io import StringIO
import csv
from typing import List

from fastapi import APIRouter, Depends
from fastapi.responses import Response
from sqlalchemy.orm import Session

from core.db import get_db
from core.models import Metric

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/", summary="Exporta métricas em CSV")
def export_metrics(db: Session = Depends(get_db)) -> Response:
	metrics: List[Metric] = db.query(Metric).all()
	output = StringIO()
	writer = csv.writer(output)
	writer.writerow(["id", "post_id", "impressions", "engagement", "ctr", "captured_at"])
	for m in metrics:
		writer.writerow([m.id, m.post_id, m.impressions, m.engagement, m.ctr or "", m.captured_at.isoformat()])
	return Response(content=output.getvalue(), media_type="text/csv")
