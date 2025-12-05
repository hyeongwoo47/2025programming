import streamlit as st
import os
from dotenv import load_dotenv

# .env 파일에서 환경 변수 로드 (에러 발생 시 무시)
try:
    load_dotenv()
except Exception:
    # .env 파일이 없거나 인코딩 오류가 있어도 계속 진행
    pass

# 페이지 설정
st.set_page_config(
    page_title="ElectroAid",
    page_icon="🔧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 세션 상태 초기화
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False
if 'username' not in st.session_state:
    st.session_state.username = None
if 'name' not in st.session_state:
    st.session_state.name = None

# 데이터베이스 초기화
from utils.database import init_db
from utils.auth import authenticate_user, register_user

init_db()

# 로그인 상태 확인
if not st.session_state.authenticated:
    # 로그인/회원가입 페이지
    st.title("🔧 ElectroAid")
    st.markdown("### AI 기반 전자기기 진단 서비스")
    
    tab1, tab2 = st.tabs(["로그인", "회원가입"])
    
    with tab1:
        st.subheader("로그인")
        username = st.text_input("사용자명", key="login_username")
        password = st.text_input("비밀번호", type="password", key="login_password")
        
        if st.button("로그인", type="primary"):
            if username and password:
                success, name, user = authenticate_user(username, password)
                if success:
                    st.session_state.authenticated = True
                    st.session_state.username = user
                    st.session_state.name = name
                    st.success(f"환영합니다, {name}님!")
                    st.rerun()
                else:
                    st.error("사용자명 또는 비밀번호가 올바르지 않습니다.")
            else:
                st.warning("사용자명과 비밀번호를 입력해주세요.")
    
    with tab2:
        st.subheader("회원가입")
        new_username = st.text_input("사용자명", key="register_username")
        new_password = st.text_input("비밀번호", type="password", key="register_password")
        new_password_confirm = st.text_input("비밀번호 확인", type="password", key="register_password_confirm")
        new_name = st.text_input("이름 (선택사항)", key="register_name")
        
        if st.button("회원가입", type="primary"):
            if new_username and new_password:
                if new_password != new_password_confirm:
                    st.error("비밀번호가 일치하지 않습니다.")
                else:
                    success, message = register_user(new_username, new_password, new_name)
                    if success:
                        st.success(message)
                        st.info("이제 로그인 탭에서 로그인할 수 있습니다.")
                    else:
                        st.error(message)
            else:
                st.warning("사용자명과 비밀번호를 입력해주세요.")
else:
    # 메인 애플리케이션
    st.sidebar.title(f"환영합니다, {st.session_state.name}님!")
    
    if st.sidebar.button("로그아웃"):
        st.session_state.authenticated = False
        st.session_state.username = None
        st.session_state.name = None
        st.rerun()
    
    # 메인 페이지로 이동
    from pages.main_page import main_page
    main_page()
