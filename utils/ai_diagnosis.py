import os
from openai import OpenAI
import streamlit as st
from dotenv import load_dotenv

# .env 파일에서 환경 변수 로드 (로컬 개발용, 에러 발생 시 무시)
try:
    load_dotenv()
except Exception:
    # .env 파일이 없거나 인코딩 오류가 있어도 계속 진행
    pass

def get_api_key():
    """API 키 가져오기 (우선순위: st.secrets > 환경 변수 > .env)"""
    # 1. Streamlit Cloud secrets.toml에서 가져오기 (최우선)
    try:
        api_key = st.secrets["OPENAI_API_KEY"]
        if api_key:
            return api_key
    except (KeyError, AttributeError):
        pass
    
    # 2. 환경 변수에서 가져오기
    api_key = os.getenv('OPENAI_API_KEY')
    if api_key:
        return api_key
    
    # 3. 기본값 반환
    return 'your-api-key-here'

# OpenAI API 키 설정
api_key = get_api_key()

def diagnose_from_text(symptoms, device_type="전자기기"):
    """
    텍스트 증상을 기반으로 AI 진단 수행
    실제로는 OpenAI API를 사용하지만, 여기서는 시뮬레이션 버전 제공
    """
    # API 키 가져오기 (함수 내에서 매번 호출)
    current_api_key = get_api_key()
    
    # OpenAI API가 설정되어 있으면 실제 API 사용
    if current_api_key and current_api_key != 'your-api-key-here':
        try:
            client = OpenAI(api_key=current_api_key)
            prompt = f"""
            다음 전자기기 고장 증상을 분석하고 진단해주세요.
            
            기기 종류: {device_type}
            증상: {symptoms}
            
            다음 형식으로 답변해주세요:
            1. 진단 결과: [고장 원인]
            2. 심각도: [저/중/고]
            3. 수리 가능 여부: [자가수리 가능/전문가 필요]
            4. 예상 수리 비용: [비용 범위]
            """
            
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "당신은 전자기기 수리 전문가입니다."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=500
            )
            
            diagnosis = response.choices[0].message.content
            return parse_diagnosis(diagnosis)
        except Exception as e:
            st.warning(f"API 오류: {e}. 시뮬레이션 모드로 진행합니다.")
    
    # 시뮬레이션 모드 (API 키가 없을 때)
    return simulate_diagnosis(symptoms, device_type)

def diagnose_from_image(image):
    """
    이미지를 기반으로 AI 진단 수행
    실제로는 이미지 분석 API를 사용해야 하지만, 여기서는 시뮬레이션
    """
    # 이미지 분석은 Vision API가 필요하므로 여기서는 기본 진단만 제공
    return {
        "result": "이미지를 분석한 결과, 외관상 손상이나 이상이 감지되었습니다.",
        "severity": "중",
        "repairable": "자가수리 가능",
        "device_type": "스마트폰"
    }

def simulate_diagnosis(symptoms, device_type):
    """증상 기반 시뮬레이션 진단"""
    symptoms_lower = symptoms.lower()
    
    # 간단한 키워드 기반 진단
    if any(keyword in symptoms_lower for keyword in ['화면', '깨짐', '크랙', '터치']):
        return {
            "result": "디스플레이 파손으로 추정됩니다. 화면 교체가 필요할 수 있습니다.",
            "severity": "중",
            "repairable": "전문가 필요",
            "device_type": device_type
        }
    elif any(keyword in symptoms_lower for keyword in ['충전', '배터리', '전원', '꺼짐']):
        return {
            "result": "배터리 또는 충전 포트 문제로 추정됩니다. 먼저 충전 케이블과 어댑터를 확인해보세요.",
            "severity": "저",
            "repairable": "자가수리 가능",
            "device_type": device_type
        }
    elif any(keyword in symptoms_lower for keyword in ['느려짐', '멈춤', '렉', '프리즈']):
        return {
            "result": "소프트웨어 문제 또는 메모리 부족으로 추정됩니다. 재시작이나 데이터 정리를 시도해보세요.",
            "severity": "저",
            "repairable": "자가수리 가능",
            "device_type": device_type
        }
    elif any(keyword in symptoms_lower for keyword in ['물', '침수', '젖음']):
        return {
            "result": "액체 침수로 추정됩니다. 즉시 전원을 끄고 전문가에게 맡기는 것이 좋습니다.",
            "severity": "고",
            "repairable": "전문가 필요",
            "device_type": device_type
        }
    else:
        return {
            "result": "증상을 분석한 결과, 추가 진단이 필요할 수 있습니다. 전문가 상담을 권장합니다.",
            "severity": "중",
            "repairable": "전문가 필요",
            "device_type": device_type
        }

def parse_diagnosis(diagnosis_text):
    """진단 텍스트를 구조화된 딕셔너리로 변환"""
    # 간단한 파싱 로직 (실제로는 더 정교하게 구현 필요)
    return {
        "result": diagnosis_text,
        "severity": "중",  # 기본값
        "repairable": "자가수리 가능",
        "device_type": "전자기기"
    }

