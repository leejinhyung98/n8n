# Gmail-Slack 연동 설정 가이드

## 🚀 빠른 시작

### 1단계: Gmail API 설정

#### Google Cloud Console 설정
1. [Google Cloud Console](https://console.cloud.google.com/) 접속
2. 새 프로젝트 생성 또는 기존 프로젝트 선택
3. 좌측 메뉴에서 "API 및 서비스" → "라이브러리" 클릭
4. "Gmail API" 검색 후 활성화

#### OAuth 2.0 클라이언트 ID 생성
1. "API 및 서비스" → "사용자 인증 정보" 클릭
2. "사용자 인증 정보 만들기" → "OAuth 클라이언트 ID" 선택
3. 애플리케이션 유형: **데스크톱 앱** 선택
4. 이름 입력 후 "만들기" 클릭
5. JSON 다운로드 → `credentials.json`으로 저장
6. 프로젝트 루트 디렉토리에 `credentials.json` 파일 배치

```bash
# 파일 구조
n8n/
├── credentials.json  ← 여기에 배치
├── app/
└── docker-compose.yaml
```

### 2단계: Slack Bot 설정

#### Slack App 생성
1. [Slack API](https://api.slack.com/apps) 접속
2. "Create New App" 클릭
3. "From scratch" 선택
4. App Name 입력 (예: Gmail Notifier)
5. 워크스페이스 선택

#### Bot Token Scopes 추가
1. 좌측 메뉴에서 "OAuth & Permissions" 클릭
2. "Scopes" → "Bot Token Scopes" 섹션으로 스크롤
3. 다음 권한 추가:
   - `chat:write` - 메시지 전송 권한
   - `channels:read` - 채널 정보 읽기 권한

#### 워크스페이스에 설치
1. 페이지 상단 "Install to Workspace" 클릭
2. 권한 허용
3. **Bot User OAuth Token** 복사 (xoxb-로 시작)

#### 채널 ID 확인
1. Slack 앱에서 알림을 받을 채널 열기
2. 채널 이름 클릭 → 하단으로 스크롤
3. 채널 ID 복사 (C로 시작하는 문자열)

**또는** 우클릭 → "링크 복사" 후 URL에서 ID 확인:
```
https://app.slack.com/client/T.../C1234567890
                                  ^^^^^^^^^^^
                                  채널 ID
```

#### Bot을 채널에 초대
1. 알림을 받을 채널에서 `/invite @앱이름` 입력
2. 또는 채널 멤버 추가에서 Bot 검색 후 추가

### 3단계: 환경 변수 설정

#### .env 파일 생성
```bash
# 프로젝트 루트에서
cp app/.env.example .env
```

#### .env 파일 편집
```env
# Gmail API 설정
GMAIL_CREDENTIALS_PATH=credentials.json
GMAIL_TOKEN_PATH=token.json
GMAIL_CHECK_INTERVAL=60

# Slack Bot Token (2단계에서 복사한 값 — 저장소/문서에는 실제 토큰을 넣지 마세요)
SLACK_BOT_TOKEN=paste_your_bot_token_here
SLACK_CHANNEL_ID=C1234567890

# FastAPI 설정
API_HOST=0.0.0.0
API_PORT=8000
```

### 4단계: 실행

#### 방법 A: 로컬 실행 (개발용)

```bash
# 1. 의존성 설치
pip install -r app/requirements.txt

# 2. Gmail OAuth 인증 (첫 실행 시만)
python -c "from app.services.gmail_service import GmailService; from app.config import get_settings; s = get_settings(); GmailService(s.gmail_credentials_path, s.gmail_token_path)"
# → 브라우저가 열리면 Google 계정으로 로그인하고 권한 허용

# 3. FastAPI 서버 실행
cd app
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

#### 방법 B: Docker 실행 (프로덕션)

```bash
# 1. Gmail OAuth 인증 (로컬에서 먼저 실행)
pip install google-auth google-auth-oauthlib google-api-python-client
python -c "from app.services.gmail_service import GmailService; from app.config import get_settings; s = get_settings(); GmailService(s.gmail_credentials_path, s.gmail_token_path)"
# → token.json 파일이 생성됨

# 2. Docker Compose로 실행
docker-compose up -d gmail-slack-api

# 3. 로그 확인
docker-compose logs -f gmail-slack-api
```

## ✅ 동작 확인

### 1. API 상태 확인
```bash
curl http://localhost:8000/
curl http://localhost:8000/health
```

### 2. 로그 확인
```bash
# 로컬 실행 시
# 터미널에서 실시간 로그 확인

# Docker 실행 시
docker-compose logs -f gmail-slack-api
```

### 3. 테스트 이메일 발송
1. 본인의 Gmail 주소로 테스트 이메일 발송
2. 이메일을 읽지 않은 상태로 유지
3. 60초 후 (또는 설정한 간격 후) Slack 채널 확인

## 🔧 커스터마이징

### 이메일 확인 주기 변경
`.env` 파일에서 조정:
```env
GMAIL_CHECK_INTERVAL=30  # 30초마다 확인
```

### 이메일 자동 읽음 처리
`app/utils/scheduler.py` 파일의 63번째 줄 주석 해제:
```python
# 선택적: 이메일을 읽음으로 표시
self.gmail_service.mark_as_read(message['id'])  # ← 주석 해제
```

### Slack 메시지 포맷 변경
`app/services/slack_service.py`의 `format_gmail_message` 메서드 수정

### 특정 발신자만 필터링
`app/services/gmail_service.py`의 `get_unread_messages` 메서드에서 쿼리 수정:
```python
q='is:unread from:특정이메일@example.com'
```

## 🐛 문제 해결

### Gmail 인증 오류
**증상**: `credentials.json not found` 또는 인증 실패
**해결**:
- `credentials.json` 파일이 프로젝트 루트에 있는지 확인
- Google Cloud Console에서 OAuth 동의 화면 설정 완료 확인
- 테스트 사용자에 본인 Gmail 추가 (앱이 게시되지 않은 경우)

### Slack 메시지 전송 실패
**증상**: `not_in_channel` 오류
**해결**:
- Bot이 채널에 초대되었는지 확인
- `/invite @봇이름` 명령으로 Bot 초대

**증상**: `invalid_auth` 오류
**해결**:
- `.env` 파일의 `SLACK_BOT_TOKEN` 확인
- Bot User OAuth Token (xoxb-로 시작)인지 확인

### 스케줄러가 작동하지 않음
**증상**: 로그에 아무것도 출력되지 않음
**해결**:
- 로그 레벨 확인
- `.env` 파일이 올바르게 로드되는지 확인
- Docker 실행 시 볼륨 마운트 확인

### token.json 관련 오류
**증상**: `Refresh token must be...` 오류
**해결**:
```bash
# token.json 삭제 후 재인증
rm token.json
python -c "from app.services.gmail_service import GmailService; from app.config import get_settings; s = get_settings(); GmailService(s.gmail_credentials_path, s.gmail_token_path)"
```

## 📊 모니터링

### 로그 레벨 조정
`app/main.py`에서 로그 레벨 변경:
```python
logging.basicConfig(
    level=logging.DEBUG,  # INFO → DEBUG로 변경
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
```

### 처리된 이메일 수 확인
로그에서 다음 메시지 찾기:
```
Found X new emails
Sent email abc123 to Slack
```

## 🔒 보안 권장사항

1. **환경 변수 보호**
   - `.env` 파일을 절대 Git에 커밋하지 마세요
   - `.gitignore`에 추가되어 있는지 확인

2. **인증 파일 보호**
   - `credentials.json`, `token.json`도 Git에 포함 금지
   - 서버에서는 적절한 권한 설정 (chmod 600)

3. **Slack Token 관리**
   - Bot Token은 안전한 곳에 보관
   - 주기적으로 토큰 재생성 권장

4. **Gmail API 쿼터**
   - 하루 10억 쿼터 단위 제한
   - 1분당 250 쿼터 단위 제한
   - 확인 간격을 너무 짧게 설정하지 마세요

## 📞 지원

문제가 발생하면 다음을 확인하세요:
1. 로그 파일 확인
2. `.env` 파일 설정 재확인
3. Gmail API 및 Slack API 권한 확인
4. 네트워크 연결 확인

추가 질문이 있으시면 GitHub Issues를 생성해주세요!

