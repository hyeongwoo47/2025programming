import streamlit as st
from PIL import Image
import io
from streamlit_folium import st_folium
from utils.ai_diagnosis import diagnose_from_text, diagnose_from_image
from utils.repair_guide import get_repair_guide
from utils.database import save_diagnosis, get_diagnosis_history
from utils.repair_shop import get_nearby_shops, create_map
from utils.database import get_repair_shops
import pandas as pd

def main_page():
    st.title("🔧 ElectroAid - 전자기기 진단")
    st.markdown("---")
    
    # 탭 구성
    tab1, tab2, tab3 = st.tabs(["진단하기", "진단 기록", "수리점 찾기"])
    
    with tab1:
        st.header("고장 진단")
        st.markdown("사진을 업로드하거나 증상을 입력하여 진단을 시작하세요.")
        
        # 입력 방식 선택
        input_method = st.radio(
            "입력 방식 선택",
            ["증상 입력", "사진 업로드"],
            horizontal=True
        )
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            device_type = st.selectbox(
                "기기 종류",
                ["스마트폰", "노트북", "태블릿", "스마트워치", "이어폰", "기타"]
            )
        
        with col2:
            symptoms = ""
            uploaded_image = None
            
            if input_method == "증상 입력":
                symptoms = st.text_area(
                    "증상 설명",
                    placeholder="예: 화면이 깨졌어요, 충전이 안 돼요, 기기가 느려졌어요 등",
                    height=100
                )
            else:
                uploaded_image = st.file_uploader(
                    "사진 업로드",
                    type=['png', 'jpg', 'jpeg'],
                    help="고장난 기기의 사진을 업로드하세요"
                )
                if uploaded_image:
                    image = Image.open(uploaded_image)
                    st.image(image, caption="업로드된 이미지", use_container_width=True)
                    symptoms = st.text_area(
                        "추가 증상 설명 (선택사항)",
                        placeholder="사진으로 설명하기 어려운 추가 증상을 입력하세요",
                        height=50
                    )
        
        if st.button("🔍 진단 시작", type="primary", use_container_width=True):
            if (input_method == "증상 입력" and symptoms) or (input_method == "사진 업로드" and uploaded_image):
                with st.spinner("진단 중... 잠시만 기다려주세요."):
                    # 진단 수행
                    if input_method == "사진 업로드":
                        diagnosis = diagnose_from_image(uploaded_image)
                        if symptoms:
                            # 텍스트 증상도 함께 분석
                            text_diagnosis = diagnose_from_text(symptoms, device_type)
                            diagnosis['result'] = f"{diagnosis['result']}\n\n추가 증상 분석: {text_diagnosis['result']}"
                    else:
                        diagnosis = diagnose_from_text(symptoms, device_type)
                    
                    diagnosis['device_type'] = device_type
                    
                    # 진단 결과 표시
                    st.success("진단이 완료되었습니다!")
                    st.markdown("---")
                    
                    # 진단 결과
                    st.subheader("📋 진단 결과")
                    st.info(diagnosis['result'])
                    
                    # 심각도 표시
                    severity_colors = {
                        "저": "🟢",
                        "중": "🟡",
                        "고": "🔴"
                    }
                    severity = diagnosis.get('severity', '중')
                    st.metric("심각도", f"{severity_colors.get(severity, '⚪')} {severity}")
                    
                    # 수리 가능 여부
                    repairable = diagnosis.get('repairable', '자가수리 가능')
                    st.metric("수리 가능 여부", repairable)
                    
                    # 수리 가이드
                    if severity in ["저", "중"]:
                        st.markdown("---")
                        st.subheader("🔧 수리 가이드")
                        guide = get_repair_guide(severity, diagnosis['result'])
                        
                        st.markdown(f"### {guide['title']}")
                        for step in guide['steps']:
                            st.markdown(f"- {step}")
                        
                        st.markdown("### 📹 관련 영상")
                        for i, link in enumerate(guide['video_links'], 1):
                            st.markdown(f"{i}. [영상 링크 {i}]({link})")
                    
                    # 진단 기록 저장
                    save_diagnosis(
                        st.session_state.username,
                        device_type,
                        symptoms if symptoms else "사진 업로드",
                        diagnosis['result'],
                        severity,
                        guide['title'] if severity in ["저", "중"] else "전문가 상담 필요"
                    )
                    
                    # 수리점 추천 (심각도가 높을 때)
                    if severity == "고":
                        st.markdown("---")
                        st.subheader("🏪 주변 수리점 추천")
                        st.info("심각한 문제는 전문가에게 맡기는 것을 권장합니다. 아래 '수리점 찾기' 탭에서 주변 수리점을 확인하세요.")
            else:
                st.warning("증상을 입력하거나 사진을 업로드해주세요.")
    
    with tab2:
        st.header("진단 기록")
        st.markdown("과거 진단 기록을 확인하고 비슷한 문제가 발생했을 때 참고하세요.")
        
        history = get_diagnosis_history(st.session_state.username)
        
        if history:
            for record in history:
                with st.expander(f"📱 {record['device_type']} - {record['created_at']}"):
                    col1, col2 = st.columns(2)
                    with col1:
                        st.markdown(f"**증상:** {record['symptoms']}")
                        st.markdown(f"**심각도:** {record['severity']}")
                    with col2:
                        st.markdown(f"**수리 가이드:** {record['repair_guide']}")
                    
                    st.markdown("**진단 결과:**")
                    st.info(record['diagnosis_result'])
        else:
            st.info("아직 진단 기록이 없습니다. '진단하기' 탭에서 진단을 시작해보세요.")
    
    with tab3:
        st.header("수리점 찾기")
        st.markdown("주변 수리점을 찾아보세요.")
        
        # 위치 입력 방식 선택
        location_method = st.radio(
            "위치 입력 방식",
            ["수동 입력", "현재 위치 사용"],
            horizontal=True
        )
        
        user_lat = None
        user_lon = None
        
        if location_method == "수동 입력":
            col1, col2 = st.columns(2)
            with col1:
                user_lat = st.number_input("위도 (Latitude)", value=37.5665, format="%.4f")
            with col2:
                user_lon = st.number_input("경도 (Longitude)", value=126.9780, format="%.4f")
        else:
            st.info("현재 위치 기능은 브라우저의 위치 권한이 필요합니다.")
            # 실제로는 JavaScript를 사용하여 위치를 가져와야 함
            # 여기서는 기본값 사용
            user_lat = 37.5665  # 서울시청
            user_lon = 126.9780
        
        if st.button("🔍 수리점 찾기", type="primary"):
            shops = get_repair_shops()
            
            if user_lat and user_lon:
                nearby_shops = get_nearby_shops(user_lat, user_lon, shops)
                
                if nearby_shops:
                    st.success(f"{len(nearby_shops)}개의 수리점을 찾았습니다.")
                    
                    # 지도 표시
                    st.subheader("📍 지도")
                    map_obj = create_map(user_lat, user_lon, nearby_shops)
                    st_folium(map_obj, width=700, height=500)
                    
                    # 수리점 목록
                    st.subheader("📋 수리점 목록")
                    for shop in nearby_shops:
                        with st.container():
                            st.markdown(f"### {shop['name']}")
                            col1, col2 = st.columns(2)
                            with col1:
                                st.markdown(f"**주소:** {shop['address']}")
                                st.markdown(f"**전화:** {shop['phone']}")
                            with col2:
                                st.markdown(f"**거리:** {shop['distance']} km")
                                st.markdown(f"**평점:** ⭐ {shop['rating']}")
                            st.markdown("---")
                else:
                    st.warning("주변에 수리점을 찾을 수 없습니다. 검색 반경을 늘려보세요.")
            else:
                st.error("위치 정보를 입력해주세요.")

