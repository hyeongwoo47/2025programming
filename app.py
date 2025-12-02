import streamlit as st
from streamlit_authenticator import Authenticate
import yaml
from yaml.loader import SafeLoader
import os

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

# 데이터베이스 초기화
from utils.database import init_db
init_db()

# 인증 설정 파일이 없으면 생성
if not os.path.exists('config.yaml'):
    config = {
        'credentials': {
            'usernames': {}
        },
        'cookie': {
            'expiry_days': 30,
            'key': 'electroaid_auth_key',
            'name': 'electroaid_cookie'
        },
        'preauthorized': {
            'emails': []
        }
    }
    with open('config.yaml', 'w') as file:
        yaml.dump(config, file, default_flow_style=False)

# 설정 파일 로드
with open('config.yaml') as file:
    config = yaml.load(file, Loader=SafeLoader)

# 인증자 생성
authenticator = Authenticate(
    config['credentials'],
    config['cookie']['name'],
    config['cookie']['key'],
    config['cookie']['expiry_days'],
    config['preauthorized']
)

# 로그인 상태 확인
if not st.session_state.authenticated:
    # 로그인/회원가입 페이지
    st.title("🔧 ElectroAid")
    st.markdown("### AI 기반 전자기기 진단 서비스")
    
    tab1, tab2 = st.tabs(["로그인", "회원가입"])
    
    with tab1:
        name, authentication_status, username = authenticator.login('Login', 'main')
        
        if authentication_status == False:
            st.error('아이디/비밀번호가 올바르지 않습니다.')
        elif authentication_status == None:
            st.warning('아이디와 비밀번호를 입력해주세요.')
        elif authentication_status:
            st.session_state.authenticated = True
            st.session_state.username = username
            st.session_state.name = name
            st.rerun()
    
    with tab2:
        try:
            if authenticator.register_user('Register user', preauthorization=False):
                st.success('회원가입이 완료되었습니다!')
                # 설정 파일 저장
                with open('config.yaml', 'w') as file:
                    yaml.dump(config, file, default_flow_style=False)
        except Exception as e:
            st.error(str(e))
else:
    # 메인 애플리케이션
    st.sidebar.title(f"환영합니다, {st.session_state.name}님!")
    authenticator.logout('로그아웃', 'sidebar')
    
    # 메인 페이지로 이동
    from pages.main_page import main_page
    main_page()

