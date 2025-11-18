# Dockerfile
# 파이썬 3.9 버전을 기반 이미지로 사용
FROM python:3.9-slim

# 컨테이너 내부의 작업 디렉토리를 /app으로 설정
WORKDIR /app

# 로컬의 requirements.txt 파일을 컨테이너의 /app 디렉토리로 복사
COPY requirements.txt .

# requirements.txt에 명시된 모든 Python 의존성 설치
RUN pip install --no-cache-dir -r requirements.txt

# 로컬의 모든 프로젝트 파일 (app.py, data.json, Templates 등)을 /app 디렉토리로 복사
COPY . .

# Flask 애플리케이션이 실행될 포트를 외부에 노출 (기본 5000)
EXPOSE 5000

# 컨테이너가 시작될 때 실행될 명령어 (Flask 앱 실행)
CMD ["python", "app.py"]