# 수리 가이드 데이터베이스

REPAIR_GUIDES = {
    "저": {
        "배터리/충전": {
            "title": "배터리 및 충전 문제 해결",
            "steps": [
                "1. 충전 케이블과 어댑터를 다른 것으로 교체해보세요.",
                "2. 충전 포트에 먼지나 이물질이 있는지 확인하고 청소하세요.",
                "3. 기기를 재시작해보세요.",
                "4. 배터리 설정에서 배터리 상태를 확인하세요."
            ],
            "video_links": [
                "https://www.youtube.com/results?search_query=스마트폰+충전+문제+해결",
                "https://www.youtube.com/results?search_query=배터리+교체+방법"
            ]
        },
        "느려짐/멈춤": {
            "title": "기기 속도 저하 및 멈춤 문제 해결",
            "steps": [
                "1. 기기를 재시작하세요 (강제 재시작 포함).",
                "2. 사용하지 않는 앱을 종료하고 백그라운드 앱을 정리하세요.",
                "3. 저장 공간을 확인하고 불필요한 파일을 삭제하세요.",
                "4. 캐시 데이터를 정리하세요.",
                "5. 소프트웨어 업데이트를 확인하세요."
            ],
            "video_links": [
                "https://www.youtube.com/results?search_query=스마트폰+느려짐+해결",
                "https://www.youtube.com/results?search_query=스마트폰+최적화"
            ]
        },
        "기본": {
            "title": "일반적인 문제 해결 방법",
            "steps": [
                "1. 기기를 완전히 재시작하세요.",
                "2. 최근 설치한 앱이나 변경사항을 확인하세요.",
                "3. 기기의 기본 설정을 확인하세요.",
                "4. 문제가 지속되면 전문가 상담을 받으세요."
            ],
            "video_links": [
                "https://www.youtube.com/results?search_query=전자기기+수리+방법"
            ]
        }
    },
    "중": {
        "화면": {
            "title": "디스플레이 문제 해결",
            "steps": [
                "1. 화면에 보호 필름이나 케이스가 간섭하는지 확인하세요.",
                "2. 화면 밝기 설정을 조정해보세요.",
                "3. 터치 반응을 확인하고 화면을 청소하세요.",
                "4. 화면이 깨진 경우 전문 수리점에서 교체가 필요합니다."
            ],
            "video_links": [
                "https://www.youtube.com/results?search_query=스마트폰+화면+교체",
                "https://www.youtube.com/results?search_query=디스플레이+수리"
            ]
        },
        "기본": {
            "title": "중간 수준 문제 해결",
            "steps": [
                "1. 문제를 정확히 파악하기 위해 전문가 상담을 권장합니다.",
                "2. 수리 가이드를 따라 자가 수리를 시도해볼 수 있습니다.",
                "3. 문제가 복잡하면 주변 수리점을 방문하세요."
            ],
            "video_links": [
                "https://www.youtube.com/results?search_query=전자기기+수리+가이드"
            ]
        }
    },
    "고": {
        "기본": {
            "title": "심각한 문제 - 전문가 상담 필요",
            "steps": [
                "1. 즉시 기기 사용을 중단하세요.",
                "2. 데이터 백업을 시도하세요 (가능한 경우).",
                "3. 주변 수리점을 찾아 전문가에게 맡기세요.",
                "4. 보증 기간 내라면 제조사 서비스센터를 이용하세요."
            ],
            "video_links": [
                "https://www.youtube.com/results?search_query=전자기기+서비스센터+방문"
            ]
        }
    }
}

def get_repair_guide(severity, diagnosis_result):
    """진단 결과에 따른 수리 가이드 반환"""
    severity_key = severity if severity in REPAIR_GUIDES else "중"
    
    # 진단 결과에서 키워드 추출
    result_lower = diagnosis_result.lower()
    
    if "배터리" in result_lower or "충전" in result_lower:
        guide_key = "배터리/충전"
    elif "화면" in result_lower or "디스플레이" in result_lower:
        guide_key = "화면"
    elif "느려" in result_lower or "멈춤" in result_lower:
        guide_key = "느려짐/멈춤"
    else:
        guide_key = "기본"
    
    if guide_key in REPAIR_GUIDES[severity_key]:
        return REPAIR_GUIDES[severity_key][guide_key]
    else:
        return REPAIR_GUIDES[severity_key]["기본"]

