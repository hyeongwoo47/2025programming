import sqlite3
import os
from datetime import datetime

DB_PATH = 'electroaid.db'

def get_db_connection():
    """데이터베이스 연결 반환"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """데이터베이스 초기화 및 테이블 생성"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # 사용자 테이블
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            name TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # 진단 기록 테이블
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS diagnosis_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            device_type TEXT,
            symptoms TEXT,
            diagnosis_result TEXT,
            severity TEXT,
            repair_guide TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # 수리점 정보 테이블
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS repair_shops (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            address TEXT,
            latitude REAL,
            longitude REAL,
            phone TEXT,
            rating REAL DEFAULT 0.0
        )
    ''')
    
    # 샘플 수리점 데이터 추가 (서울 지역)
    cursor.execute('SELECT COUNT(*) FROM repair_shops')
    if cursor.fetchone()[0] == 0:
        sample_shops = [
            ('삼성전자 서비스센터 강남점', '서울시 강남구 테헤란로 123', 37.4979, 127.0276, '02-1234-5678', 4.5),
            ('LG전자 서비스센터 홍대점', '서울시 마포구 홍익로 456', 37.5563, 126.9236, '02-2345-6789', 4.3),
            ('애플 공식 서비스센터', '서울시 강남구 신사동 789', 37.5172, 127.0473, '02-3456-7890', 4.7),
            ('전자기기 수리 전문점', '서울시 종로구 종로 321', 37.5700, 126.9910, '02-4567-8901', 4.2),
            ('스마트폰 수리센터', '서울시 서초구 서초대로 654', 37.4837, 127.0324, '02-5678-9012', 4.4),
        ]
        cursor.executemany('''
            INSERT INTO repair_shops (name, address, latitude, longitude, phone, rating)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', sample_shops)
    
    conn.commit()
    conn.close()

def save_diagnosis(username, device_type, symptoms, diagnosis_result, severity, repair_guide):
    """진단 기록 저장"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO diagnosis_history 
        (username, device_type, symptoms, diagnosis_result, severity, repair_guide)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (username, device_type, symptoms, diagnosis_result, severity, repair_guide))
    
    conn.commit()
    conn.close()

def get_diagnosis_history(username):
    """사용자의 진단 기록 조회"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT * FROM diagnosis_history 
        WHERE username = ? 
        ORDER BY created_at DESC
    ''', (username,))
    
    results = cursor.fetchall()
    conn.close()
    return results

def get_repair_shops(latitude=None, longitude=None, limit=10):
    """수리점 정보 조회 (위치 기반 정렬 가능)"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    if latitude and longitude:
        # 거리 계산하여 정렬 (간단한 유클리드 거리)
        cursor.execute('''
            SELECT *, 
            ((latitude - ?) * (latitude - ?) + (longitude - ?) * (longitude - ?)) as distance
            FROM repair_shops
            ORDER BY distance
            LIMIT ?
        ''', (latitude, latitude, longitude, longitude, limit))
    else:
        cursor.execute('SELECT * FROM repair_shops LIMIT ?', (limit,))
    
    results = cursor.fetchall()
    conn.close()
    return results

def create_user(username, password_hash, name):
    """새 사용자 생성"""
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute('''
            INSERT INTO users (username, password_hash, name)
            VALUES (?, ?, ?)
        ''', (username, password_hash, name))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

def get_user(username):
    """사용자 정보 조회"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
    user = cursor.fetchone()
    conn.close()
    return user

