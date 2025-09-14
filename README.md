# 퀴즈 웹사이트

## 프로젝트 소개
이 프로젝트는 Flask를 사용하여 구현된 간단한 웹 기반 퀴즈 애플리케이션입니다. 사용자는 로그인하여 퀴즈를 풀고, 결과를 확인할 수 있습니다.

## 주요 기능
- 사용자 로그인/로그아웃
- 퀴즈 풀이 (CSV 파일 기반)
- 퀴즈 결과 확인

## 시작하기

### 1. 환경 설정
프로젝트를 로컬에서 실행하려면 Python 3.8 이상이 설치되어 있어야 합니다.

1.  **가상 환경 생성 및 활성화**

    ```bash
    python -m venv venv
    # Windows
    .\venv\Scripts\activate
    # macOS/Linux
    source venv/bin/activate
    ```

2.  **필요한 패키지 설치**

    ```bash
    pip install -r requirements.txt
    ```

### 2. 애플리케이션 실행

1.  **데이터베이스 초기화 및 앱 실행**

    ```bash
    python app.py
    ```

2.  웹 브라우저에서 `http://127.0.0.1:5000/` 으로 접속합니다.

## 파일 구조

- `app.py`: Flask 애플리케이션의 메인 코드.
- `quiz.csv`: 퀴즈 데이터를 포함하는 CSV 파일.
- `requirements.txt`: 프로젝트에 필요한 Python 패키지 목록.
- `templates/`: HTML 템플릿 파일들을 포함하는 디렉토리.
  - `base.html`: 기본 레이아웃 템플릿.
  - `login.html`: 로그인 페이지 템플릿.
  - `quiz.html`: 퀴즈 페이지 템플릿.
  - `results.html`: 결과 페이지 템플릿.
- `users.db`: 사용자 정보를 저장하는 SQLite 데이터베이스 파일 (앱 실행 시 자동 생성).

## 기여
이 프로젝트에 기여하고 싶으시면, 언제든지 Pull Request를 보내주세요.

## 라이선스
이 프로젝트는 MIT 라이선스를 따릅니다.
