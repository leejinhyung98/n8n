# Gmail-Slack 연동 실행 가이드

## 🚀 빠른 실행

### 현재 상태 확인

```bash
# Docker 컨테이너 상태 확인
docker-compose ps

# 로컬 프로세스 확인
Get-Process | Where-Object {$_.ProcessName -like "*uvicorn*"}
```

## 📋 실행 방법 선택

### 방법 1: 로컬 실행 (개발/테스트용) ⚡

**장점:**
- 빠른 시작
- 코드 수정 시 자동 재로드
- 실시간 로그 확인

**실행:**
```bash
# 1. app 디렉토리로 이동
cd app

# 2. 서버 실행
uvicorn main:app --host 0.0.0.0 --port 8000 --reload

# 3. 브라우저에서 확인
# http://localhost:8000/docs
```

**중지:**
- 터미널에서 `Ctrl+C`

**로그 확인:**
- 터미널에서 실시간으로 표시됨

---

### 방법 2: Docker Compose 실행 (프로덕션용) 🐳

**장점:**
- 격리된 환경
- 서버 재시작 시 자동 재시작
- 배포에 적합

**실행:**

```bash
# 1. 기존 컨테이너 중지 (실행 중인 경우)
docker-compose down

# 2. 이미지 빌드
docker-compose build gmail-slack-api

# 3. 컨테이너 시작 (백그라운드)
docker-compose up -d gmail-slack-api

# 4. 상태 확인
docker-compose ps

# 5. 로그 확인
docker-compose logs -f gmail-slack-api
```

**중지:**
```bash
docker-compose stop gmail-slack-api
```

**완전 삭제:**
```bash
docker-compose down
```

**재시작:**
```bash
docker-compose restart gmail-slack-api
```

---

## 🔍 현재 무엇이 실행 중인지 확인

### 포트 8000 확인
```bash
# Windows
netstat -ano | findstr :8000

# 또는 PowerShell
Get-NetTCPConnection -LocalPort 8000 | Select-Object State, OwningProcess
```

### Docker 컨테이너 확인
```bash
docker-compose ps
```

### 로컬 프로세스 확인
```bash
Get-Process | Where-Object {$_.ProcessName -like "*uvicorn*" -or $_.ProcessName -like "*python*"}
```

---

## ⚠️ 주의사항

### 포트 충돌 방지
- **로컬과 Docker를 동시에 실행하지 마세요!**
- 둘 다 포트 8000을 사용하므로 충돌합니다
- 하나만 선택해서 실행하세요

### 로컬 → Docker 전환
```bash
# 1. 로컬 서버 중지 (Ctrl+C)
# 2. Docker 시작
docker-compose up -d gmail-slack-api
```

### Docker → 로컬 전환
```bash
# 1. Docker 중지
docker-compose stop gmail-slack-api
# 2. 로컬 시작
cd app
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

---

## 📊 정상 작동 확인

### 1. API 접속 확인
```bash
# 브라우저에서 열기
http://localhost:8000/docs

# 또는 curl
curl http://localhost:8000/docs
```

### 2. 로그 확인

**로컬 실행 시:**
- 터미널에서 실시간 표시

**Docker 실행 시:**
```bash
docker-compose logs -f gmail-slack-api
```

**확인할 내용:**
```
✅ INFO:     Application startup complete.
✅ INFO:     Scheduler started - checking emails every 60 seconds
✅ INFO:     Checking for new emails...
✅ INFO:     Found X new emails
✅ INFO:     Sent email abc123 to Slack
```

### 3. Slack 확인
- 설정한 Slack 채널에서 이메일 알림 확인

---

## 🔧 문제 해결

### "포트 8000이 이미 사용 중"
```bash
# 포트 사용 중인 프로세스 확인
netstat -ano | findstr :8000

# 프로세스 종료 (PID 확인 후)
taskkill /PID <프로세스ID> /F

# 또는 Docker 중지
docker-compose stop gmail-slack-api
```

### "credentials.json not found"
```bash
# 파일 위치 확인 (프로젝트 루트에 있어야 함)
ls credentials.json

# Docker 실행 시 볼륨 마운트 확인
docker-compose config
```

### "Slack 전송 실패"
```bash
# .env 파일 확인
type .env

# 로그에서 에러 확인
docker-compose logs gmail-slack-api | Select-String "error" -CaseSensitive
```

### 컨테이너가 계속 재시작됨
```bash
# 에러 로그 확인
docker-compose logs --tail=50 gmail-slack-api

# 일반적인 원인:
# 1. .env 파일 누락 또는 잘못된 설정
# 2. credentials.json 파일 없음
# 3. token.json 파일 없음
```

---

## 💡 유용한 명령어

### Docker 관련
```bash
# 모든 로그 보기
docker-compose logs gmail-slack-api

# 마지막 50줄만 보기
docker-compose logs --tail=50 gmail-slack-api

# 실시간 로그 (Ctrl+C로 종료)
docker-compose logs -f gmail-slack-api

# 컨테이너 셸 접속
docker-compose exec gmail-slack-api /bin/bash

# 컨테이너 재빌드 (코드 변경 시)
docker-compose build gmail-slack-api
docker-compose up -d gmail-slack-api
```

### 로컬 실행 관련
```bash
# 백그라운드 실행
Start-Process powershell -ArgumentList "cd app; uvicorn main:app --host 0.0.0.0 --port 8000" -WindowStyle Hidden

# 프로세스 찾기
Get-Process | Where-Object {$_.ProcessName -like "*uvicorn*"}

# 프로세스 종료
Stop-Process -Name uvicorn -Force
```

---

## 🎯 추천 사용 시나리오

### 개발 중 (코드 수정이 잦은 경우)
→ **로컬 실행** 추천
```bash
cd app
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### 운영 환경 (안정적으로 계속 실행)
→ **Docker 실행** 추천
```bash
docker-compose up -d gmail-slack-api
```

### 테스트/데모
→ **로컬 실행** 추천 (빠르고 간단)

---

## 📝 체크리스트

시작하기 전에 확인:
- [ ] `.env` 파일이 프로젝트 루트에 있음
- [ ] `credentials.json` 파일이 프로젝트 루트에 있음
- [ ] `token.json` 파일이 생성됨 (첫 인증 후)
- [ ] SLACK_BOT_TOKEN이 올바름
- [ ] SLACK_CHANNEL_ID가 올바름
- [ ] Bot이 Slack 채널에 초대됨
- [ ] 포트 8000이 사용 가능함

모든 체크가 완료되면 실행하세요! 🚀

