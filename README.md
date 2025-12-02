# ElectroAid - AI 기반 전자기기 진단 웹사이트

## 프로젝트 소개
ElectroAid는 AI를 활용하여 전자기기 고장 원인을 진단하고, 수리 가이드를 제공하며, 주변 수리점을 추천하는 웹 애플리케이션입니다.

## 주요 기능
1. **AI 기반 고장 진단**: 사진 업로드 또는 증상 입력을 통한 자동 진단
2. **수리 가이드 제공**: 단계별 수리 방법 및 관련 영상 링크 제공
3. **수리점 추천**: 사용자 위치 기반 주변 수리점 정보 제공
4. **진단 기록 관리**: 과거 진단 기록 저장 및 조회

## 설치 방법
```bash
pip install requirements.txt
```

## 실행 방법
```bash
streamlit run app.py
```

## 기술 스택
- Python 3.8+
- Streamlit
- SQLite (데이터베이스)
- OpenAI API (AI 진단)
- Folium (지도 표시)

