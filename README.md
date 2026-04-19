# Gmail-Slack Integration with FastAPI

n8n의 Gmail-Slack 연동을 FastAPI로 재구현한 프로젝트입니다.

## 프로젝트 구조

```
gmail-slack-integration/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI 메인 애플리케이션
│   ├── config.py            # 설정 관리
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py       # Pydantic 모델
│   ├── services/
│   │   ├── __init__.py
│   │   ├── gmail_service.py # Gmail API 서비스
│   │   └── slack_service.py # Slack API 서비스
│   ├── routers/
│   │   ├── __init__.py
│   │   └── webhooks.py      # 웹훅 라우터
│   └── utils/
│       ├── __init__.py
│       └── scheduler.py     # 이메일 확인 스케줄러
├── .env                     # 환경 변수 (생성 필요)
├── .env.example             # 환경 변수 예제
├── requirements.txt         # Python 패키지
└── docker-compose.yaml      # Docker 구성
```

## 주요 기능

- ✅ Gmail API를 통한 읽지 않은 이메일 자동 확인
- ✅ Slack Bot Token을 사용한 메시지 전송
- ✅ APScheduler를 통한 주기적 폴링
- ✅ 중복 메시지 방지 (처리된 이메일 ID 추적)
- ✅ 아름다운 Slack 메시지 포맷팅
- ✅ FastAPI 백그라운드 태스크 지원
- ✅ Docker 배포 지원

## 설정 방법

### 1. Gmail API 설정

1. [Google Cloud Console](https://console.cloud.google.com/) 접속
2. 새 프로젝트 생성
3. Gmail API 활성화
4. OAuth 2.0 클라이언트 ID 생성
   - 애플리케이션 유형: 데스크톱 앱
5. `credentials.json` 다운로드 후 프로젝트 루트에 저장

### 2. Slack Bot 설정

1. [Slack API](https://api.slack.com/apps) 접속
2. "Create New App" 클릭 → "From scratch" 선택
3. Bot Token Scopes 추가:
   - `chat:write`
   - `channels:read`
4. 앱을 워크스페이스에 설치
5. Bot User OAuth Token 복사 (xoxb-로 시작)
6. 채널 ID 확인 (채널 우클릭 → 채널 세부정보 보기)

### 3. 환경 변수 설정

```bash
# .env 파일 생성
cp .env.example .env

# .env 파일 편집
nano .env
```

`.env` 파일 내용:
```env
GMAIL_CREDENTIALS_PATH=credentials.json
GMAIL_TOKEN_PATH=token.json
GMAIL_CHECK_INTERVAL=60

SLACK_BOT_TOKEN=paste_your_bot_token_here
SLACK_CHANNEL_ID=C1234567890

API_HOST=0.0.0.0
API_PORT=8000
```

## 실행 방법

### 로컬 실행

```bash
# 의존성 설치
pip install -r app/requirements.txt

# Gmail OAuth 인증 (첫 실행 시)
python -c "from app.services.gmail_service import GmailService; from app.config import get_settings; s = get_settings(); GmailService(s.gmail_credentials_path, s.gmail_token_path)"

# FastAPI 서버 실행
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### Docker 실행

```bash
# Docker Compose로 실행
docker-compose up -d

# 로그 확인
docker-compose logs -f app
```

## API 엔드포인트

- `GET /` - 서비스 상태 확인
- `GET /health` - 헬스체크
- `POST /api/v1/gmail/webhook` - Gmail 웹훅 처리 (선택사항)

## 커스터마이징

### 이메일 확인 주기 변경

`.env` 파일에서 `GMAIL_CHECK_INTERVAL` 값을 조정하세요 (초 단위).

### 이메일 자동 읽음 표시

`app/utils/scheduler.py`의 `check_and_forward_emails` 메서드에서 주석 해제:

```python
# 이메일을 읽음으로 표시
self.gmail_service.mark_as_read(message['id'])
```

### Slack 메시지 포맷 변경

`app/services/slack_service.py`의 `format_gmail_message` 메서드를 수정하세요.

## 문제 해결

### Gmail 인증 오류

- `credentials.json` 파일이 올바른 위치에 있는지 확인
- Google Cloud Console에서 OAuth 동의 화면 설정 확인

### Slack 메시지 전송 실패

- Bot Token이 올바른지 확인
- 채널 ID가 정확한지 확인
- Bot이 해당 채널에 초대되었는지 확인

### 스케줄러 작동 안 함

- 로그 확인: `docker-compose logs -f app`
- 환경 변수가 올바르게 설정되었는지 확인

## 라이선스

MIT License

## 기여

이슈 및 풀 리퀘스트는 언제든 환영합니다!

