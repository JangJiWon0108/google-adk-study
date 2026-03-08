# Google ADK Study Repository

## 📋 프로젝트 개요

이 프로젝트는 Google ADK(Application Development Kit) 학습을 위한 종합적인 레포지토리입니다. 다양한 LLM(Large Language Model) API 활용, FastAPI를 통한 웹 서비스 개발, 그리고 데이터베이스 연동에 대한 실습 코드와 교육 자료를 포함하고 있습니다.

## 🛠 기술 스택

- **Python**: 3.13+
- **LLM APIs**: OpenAI GPT, Google Gemini, Anthropic Claude
- **웹 프레임워크**: FastAPI, Uvicorn
- **데이터베이스**: PostgreSQL (psycopg2-binary)
- **데이터 검증**: Pydantic
- **ORM**: SQLAlchemy
- **기타**: Colorama (콘솔 색상)

## 📁 디렉터리 구조

```
google-adk-study/
│
├── README.md                    # 프로젝트 문서
├── main.py                     # 메인 진입점
├── pyproject.toml              # 프로젝트 설정 및 의존성
├── uv.lock                     # 의존성 잠금 파일
│
├── adk-개인학습/                 # 개인 학습 자료
│   └── muilti_tool_agent/      # 멀티 툴 에이전트 구현
│
├── adk-교육/                    # 교육용 자료
│   └── 01. 사전학습/            # 기초 학습 내용
│       ├── 01-llm-answer/      # CLI 기반 LLM 응답 예제
│       ├── 02-fastapi-llm-answer/ # FastAPI LLM 서비스
│       ├── 03-output-pydantic-error-handle/ # Pydantic 오류 처리
│       ├── 04-multi-llm/       # 다중 LLM 사용법
│       ├── 05-temperature/     # 온도 설정 테스트
│       └── 06-CoT-Prompt/      # Chain of Thought 프롬프트
│
└── base/                       # 기본 구현체
    ├── fast_api/               # FastAPI 기본 구조
    ├── pydantic/               # Pydantic 활용 예제
    └── sqlalchemy/             # SQLAlchemy 기본 구현
```

## 📖 학습 내용

### 1. 기본 LLM 활용 (01-llm-answer)
- Google Gemini API 사용법
- OpenAI API 사용법
- 스트리밍/비스트리밍 응답 처리
- 로깅 및 예외 처리

### 2. FastAPI 통합 (02-fastapi-llm-answer)
- RESTful API 설계
- 요청/응답 모델 정의
- 비동기 처리

### 3. 데이터 검증 및 오류 처리 (03-output-pydantic-error-handle)
- Pydantic을 통한 데이터 검증
- 구조화된 LLM 출력 처리
- 오류 처리 전략

### 4. 다중 LLM 활용 (04-multi-llm)
- 여러 LLM 서비스 동시 사용
- API별 특성 비교
- 성능 및 비용 최적화

### 5. 프롬프트 엔지니어링 (05-temperature, 06-CoT-Prompt)
- Temperature 설정 최적화
- Chain of Thought 기법
- 프롬프트 설계 패턴

## 🔧 기본 구현체 활용

### FastAPI 기본 구조
```python
# base/fast_api/main.py 참조
from fastapi import FastAPI
from api.api_route import router

app = FastAPI(title="Fast API Server")
app.include_router(router, prefix="/jjw")
```

### Pydantic 활용
- 데이터 모델 정의
- 커스텀 검증 로직
- JSON 변환 처리

### SQLAlchemy 기본 CRUD
- 데이터베이스 연결
- 모델 정의
- CRUD 작업

## 🤝 기여 방법

1. 이 저장소를 포크합니다.
2. 새로운 기능 브랜치를 생성합니다. (`git checkout -b feature/AmazingFeature`)
3. 변경사항을 커밋합니다. (`git commit -m 'Add some AmazingFeature'`)
4. 브랜치에 푸시합니다. (`git push origin feature/AmazingFeature`)
5. Pull Request를 열어주세요.

## 📝 라이센스

이 프로젝트는 학습 목적으로 제작되었습니다.

## 📞 연락처

프로젝트에 대한 질문이나 제안사항이 있으시면 언제든지 연락해주세요.

---

**⚠️ 중요사항**
- API 키는 절대 공개 저장소에 커밋하지 마세요.
- `.env` 파일을 `.gitignore`에 추가하여 실수로 업로드되지 않도록 주의하세요.
- 각 LLM 서비스의 사용량과 요금을 주의 깊게 모니터링하세요.