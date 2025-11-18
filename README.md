# 캡스톤 프로젝트 소개 웹 (Local + Docker)

본 저장소는 'Mood-Movie: 감정 기반 영화 추천 서비스'의 소개 페이지와 API를 제공합니다.

## 1. 작품주제 (Subject)
* **제목:** Mood-Movie: 감정 기반 영화 추천 서비스
* **요약:** 사용자의 현재 기분(감정)을 인식/입력받아, 그에 맞는 영화를 추천하는 웹 어플리케이션.

## 2. 실용적 근거 (Rationale)
* **문제:** 기존 장르 기반 추천의 한계, 사용자의 감정 상태를 반영하는 추천 서비스 부족.
* **근거:** 딥러닝 감정 인식 기술을 활용한 개인화 서비스 요구 증대.
* **기대 가치:** 영화 선택 시간 단축 및 감정 만족도 극대화.

## 3. 핵심기능 (Features)
* **기능 1:** 감정 입력 (이모지 또는 텍스트).
* **기능 2:** AI 기반 감정 분석 및 영화 추천 (3~5가지 제공).
* **기능 3:** 추천 영화의 상세 정보(줄거리, 평점 등) 제공.

## 4. 구현환경 (Environment)
* **Front-End:** HTML5, CSS3
* **Back-End:** Python (Flask), Jinja2
* **Runtime:** Docker
* **Deploy:** Local Docker Compose 환경 (AWS EC2/ECS 대체)

## 5. 팀원 구성 및 역할 (Team)
| 이름 | 역할 | 담당 기능 |
| :--- | :--- | :--- |
| 팀원 A | PM 및 백엔드 개발 | Flask 라우팅, API 구현, Dockerfile 작성 |
| 팀원 B | 프론트엔드 및 UI/UX | HTML 템플릿 및 디자인 |

## 6. 실행 방법 (Run)
1.  **Docker Desktop**이 실행 중인지 확인합니다.
2.  프로젝트 폴더로 이동하여 다음 명령어를 실행합니다.
    ```bash
    docker compose up --build -d
    ```
3.  웹 브라우저에서 접속합니다.
    ```
    http://localhost:5000
    ```
    * API 확인: `http://localhost:5000/api/subject` 등