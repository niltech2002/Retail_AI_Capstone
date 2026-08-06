from __future__ import annotations

from datetime import datetime, timezone
import json
from pathlib import Path

from app.core.config import settings
from app.schemas.feedback import FeedbackCreateRequest, FeedbackCreateResponse, FeedbackSummaryResponse


class FeedbackService:
    def __init__(self) -> None:
        self.log_path = Path(settings.feedback_log_path)
        self.log_path.parent.mkdir(parents=True, exist_ok=True)

    def create(self, payload: FeedbackCreateRequest) -> FeedbackCreateResponse:
        created_at = datetime.now(timezone.utc)
        record = {
            "workflow": payload.workflow,
            "helpful": payload.helpful,
            "query": payload.query,
            "session_id": payload.session_id,
            "comment": payload.comment,
            "created_at": created_at.isoformat(),
        }
        with self.log_path.open("a", encoding="utf-8") as file:
            file.write(json.dumps(record, ensure_ascii=True) + "\n")

        return FeedbackCreateResponse(status="recorded", created_at=created_at)

    def summary(self) -> FeedbackSummaryResponse:
        if not self.log_path.exists():
            return FeedbackSummaryResponse(total=0, helpful=0, unhelpful=0)

        total = 0
        helpful = 0
        with self.log_path.open("r", encoding="utf-8") as file:
            for raw_line in file:
                line = raw_line.strip()
                if not line:
                    continue
                try:
                    item = json.loads(line)
                except json.JSONDecodeError:
                    continue

                total += 1
                if bool(item.get("helpful")):
                    helpful += 1

        return FeedbackSummaryResponse(total=total, helpful=helpful, unhelpful=total - helpful)