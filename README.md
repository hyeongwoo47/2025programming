# ElectroAid - AI 기반 전자기기 진단 웹사이트

## 프로젝트 소개
ElectroAid는 AI를 활용하여 전자기기 고장 원인을 진단하고, 수리 가이드를 제공하며, 주변 수리점을 추천하는 웹 애플리케이션입니다.

## 주요 기능
1. **AI 기반 고장 진단**: 사진 업로드 또는 증상 입력을 통한 자동 진단
2. **수리 가이드 제공**: 단계별 수리 방법 및 관련 영상 링크 제공
3. **수리점 추천**: 사용자 위치 기반 주변 수리점 정보 제공
4. **진단 기록 관리**: 과거 진단 기록 저장 및 조회

## 설치 방법

### 1. 가상환경 활성화 (권장)

**PowerShell 사용 시:**
```powershell
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**명령 프롬프트 사용 시:**
```bash
venv\Scripts\activate
pip install -r requirements.txt
```

### 2. 가상환경 없이 설치 (시스템 Python 사용)

**일반 Python:**
```bash
pip install -r requirements.txt
```

**Python 3.13 사용 시 (Streamlit이 Python 3.13을 사용하는 경우):**
```powershell
# Python 3.13 경로 확인
py -3.13 -c "import sys; print(sys.executable)"

# Python 3.13에 패키지 설치
C:\Users\user\AppData\Local\Programs\Python\Python313\python.exe -m pip install -r requirements.txt
```

또는 간단하게:
```powershell
py -3.13 -m pip install -r requirements.txt
```

## 실행 방법

### 방법 1: 일반 실행
```bash
streamlit run app.py
```

### 방법 2: Python 버전 지정
```powershell
py -3.13 -m streamlit run app.py
```

## Streamlit Cloud 배포

### 배포 전 준비사항

1. **GitHub 저장소에 코드 푸시**
   ```bash
   git add .
   git commit -m "Streamlit Cloud 배포 준비"
   git push origin main
   ```

2. **Streamlit Cloud에서 배포**
   - [Streamlit Cloud](https://share.streamlit.io/)에 접속
   - GitHub 계정으로 로그인
   - "New app" 클릭
   - 저장소 선택: `hyeongwoo47/2025programming`
   - Main file path: `app.py`
   - Branch: `main`

3. **환경 변수 설정 (Secrets)**
   Streamlit Cloud 대시보드에서 "Secrets" 탭으로 이동하여 다음 형식으로 추가:
   ```toml
   OPENAI_API_KEY = "your-openai-api-key-here"
   ```
   
   또는 로컬 개발 시 `.streamlit/secrets.toml` 파일을 생성하여 동일한 형식으로 입력:
   ```toml
   OPENAI_API_KEY = "your-openai-api-key-here"
   ```
   
   **참고:** `.streamlit/secrets.toml.example` 파일을 참고하세요.

### 배포 시 주의사항

- 데이터베이스 파일(`electroaid.db`)은 자동 생성됩니다
- 사용자 정보는 데이터베이스에 안전하게 저장됩니다 (비밀번호는 해시화됨)
- 환경 변수는 Streamlit Cloud의 Secrets 기능을 통해 안전하게 관리됩니다

## 기술 스택
- Python 3.8+
- Streamlit
- SQLite (데이터베이스)
- OpenAI API (AI 진단)
- Folium (지도 표시)

