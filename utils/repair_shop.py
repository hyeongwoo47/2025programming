from geopy.distance import geodesic
import folium
from streamlit_folium import st_folium
import streamlit as st

def get_nearby_shops(user_lat, user_lon, shops, max_distance_km=10):
    """사용자 위치 기준으로 가까운 수리점 찾기"""
    nearby_shops = []
    
    user_location = (user_lat, user_lon)
    
    for shop in shops:
        shop_lat = shop['latitude']
        shop_lon = shop['longitude']
        shop_location = (shop_lat, shop_lon)
        
        distance = geodesic(user_location, shop_location).kilometers
        
        if distance <= max_distance_km:
            shop_dict = dict(shop)
            shop_dict['distance'] = round(distance, 2)
            nearby_shops.append(shop_dict)
    
    # 거리순으로 정렬
    nearby_shops.sort(key=lambda x: x['distance'])
    
    return nearby_shops

def create_map(user_lat, user_lon, shops):
    """수리점 위치를 표시하는 지도 생성"""
    # 지도 중심을 사용자 위치로 설정
    m = folium.Map(location=[user_lat, user_lon], zoom_start=12)
    
    # 사용자 위치 마커
    folium.Marker(
        [user_lat, user_lon],
        popup="내 위치",
        icon=folium.Icon(color='blue', icon='user')
    ).add_to(m)
    
    # 수리점 마커
    for shop in shops:
        folium.Marker(
            [shop['latitude'], shop['longitude']],
            popup=f"{shop['name']}<br>{shop['address']}<br>전화: {shop['phone']}",
            icon=folium.Icon(color='red', icon='wrench')
        ).add_to(m)
    
    return m

