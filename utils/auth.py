import bcrypt
from utils.database import create_user, get_user

def hash_password(password):
    """비밀번호 해시화"""
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def verify_password(password, password_hash):
    """비밀번호 검증"""
    return bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8'))

def register_user(username, password, name):
    """사용자 등록"""
    if not username or not password:
        return False, "사용자명과 비밀번호를 입력해주세요."
    
    if len(password) < 4:
        return False, "비밀번호는 최소 4자 이상이어야 합니다."
    
    password_hash = hash_password(password)
    success = create_user(username, password_hash, name or username)
    
    if success:
        return True, "회원가입이 완료되었습니다!"
    else:
        return False, "이미 존재하는 사용자명입니다."

def authenticate_user(username, password):
    """사용자 인증"""
    if not username or not password:
        return False, None, None
    
    user = get_user(username)
    if not user:
        return False, None, None
    
    if verify_password(password, user['password_hash']):
        return True, user['name'] or user['username'], user['username']
    else:
        return False, None, None

