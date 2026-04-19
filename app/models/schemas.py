from pydantic import BaseModel
from typing import Optional


class EmailWebhook(BaseModel):
    """Gmail 웹훅 데이터 모델"""
    message_id: str


class EmailMessage(BaseModel):
    """이메일 메시지 모델"""
    id: str
    subject: str
    sender: str
    date: str
    body: str
    snippet: str


class SlackMessage(BaseModel):
    """Slack 메시지 모델"""
    channel: str
    text: str
    blocks: Optional[list] = None


class HealthCheck(BaseModel):
    """헬스체크 응답 모델"""
    status: str

