import streamlit as st
import folium
from streamlit_folium import st_folium
import pandas as pd

# 1. 스트림릿 페이지 설정 (웹브라우저 탭에 표시될 타이틀)
st.set_page_config(page_title="국내 프로농구장 찾아가기", layout="wide", page_icon="🏀")

st.title("🏀 전국 남자프로농구(KBL) 경기장 위치 안내")
st.markdown("왼쪽 메뉴에서 구단을 선택하면 해당 홈구장의 위치를 지도에서 바로 확인할 수 있습니다.")

# 2. 데이터 정의 (KBL 10개 구단)
kbl_stadiums = [
    {"구단명": "원주 DB 프로미", "경기장": "원주종합체육관", "위도": 37.3491, "경도": 127.9312, "주소": "강원특별자치도 원주시 서원대로 281", "색상": "green"},
    {"구단명": "서울 Samsung 썬더스", "경기장": "잠실실내체육관", "위도": 37.5148, "경도": 127.0732, "주소": "서울특별시 송파구 올림픽로 25", "색상": "blue"},
    {"구단명": "서울 SK 나이츠", "경기장": "잠실학생체육관", "위도": 37.5126, "경도": 127.0719, "주소": "서울특별시 송파구 올림픽로 25", "색상": "red"},
    {"구단명": "고양 소노 스카이거너스", "경기장": "고양 소노 아레나", "위도": 37.6621, "경도": 126.7512, "주소": "경기도 고양시 일산서구 중앙로 1601", "색상": "cadetblue"},
    {"구단명": "수원 KT 소닉붐", "경기장": "수원 KT 소닉붐 아레나", "위도": 37.2863, "경도": 126.9800, "주소": "경기도 수원시 권선구 금곡로 46", "색상": "black"},
    {"구단명": "안양 정관장 레드부스터스", "경기장": "안양실내체육관", "위도": 37.4045, "경도": 126.9213, "주소": "경기도 안양시 동안구 평촌대로 389", "색상": "darkred"},
    {"구단명": "대구 한국가스공사 페가수스", "경기장": "대구체육관", "위도": 35.8929, "경도": 128.6053, "주소": "대구광역시 북구 대격로 105", "색상": "blue"},
    {"구단명": "창원 LG 세이커스", "경기장": "창원체육관", "위도": 35.2343, "경도": 128.6946, "주소": "경상남도 창원시 성산구 원이대로 450", "색상": "red"},
    {"구단명": "부산 KCC 이지스", "경기장": "부산 사직실내체육관", "위도": 35.1906, "경도": 129.0601, "주소": "부산광역시 동래구 사직로 55", "색상": "darkblue"},
    {"구단명": "울산 현대모비스 피버스", "경기장": "울산동천체육관", "위도": 35.5647, "경도": 129.3418, "주소": "울산광역시 중구 염포로 85", "색상": "red"}
]
df = pd.DataFrame(kbl_stadiums)

# 3. 사이드바 구성 (조건문 및 리스트 활용)
st.sidebar.header("🔍 검색 필터")

# 선택 박스에 '전체 보기'와 구단 리스트를 결합하여 제공
team_options = ["전체 보기"] + list(df["구단명"])
selected_team = st.sidebar.selectbox("원하는 구단을 선택하세요", team_options)

# 4. 사용자의 선택에 따른 데이터 필터링 (조건문 활용)
if selected_team == "전체 보기":
    filtered_df = df
    # 전체 보기일 때는 지도의 중심을 대한민국 중앙으로 설정
    map_center = [36.3, 127.8]
    zoom_level = 7
else:
    filtered_df = df[df["구단명"] == selected_team]
    # 특정 구단을 선택하면 지도의 중심을 해당 경기장 좌표로 자동 이동
    map_center = [filtered_df.iloc[0]["위도"], filtered_df.iloc[0]["경도"]]
    zoom_level = 14

# 화면을 2개의 칸(Column)으로 분할
col1, col2 = st.columns([2, 1])

with col1:
    # 5. 폴리움 지도 생성
    m = folium.Map(location=map_center, zoom_start=zoom_level)

    # 필터링된 데이터만 반복문(for)을 돌며 지도에 마커 추가
    for idx, row in filtered_df.iterrows():
        popup_html = f"""
        <div style='width:200px;'>
            <b>🏀 {row['구단명']}</b><br>
            <hr style='margin:5px 0;'>
            <b>체육관:</b> {row['경기장']}<br>
            <span style='font-size:11px; color:gray;'>{row['주소']}</span>
        </div>
        """
        folium.Marker(
            location=[row['위도'], row['경도']],
            popup=folium.Popup(popup_html, max_width=250),
            tooltip=row['구단명'],
            icon=folium.Icon(color=row['색상'], icon='info-sign')
        ).add_to(m)

    # 스트림릿 웹 화면에 지도 띄우기
    st_folium(m, width=800, height=550)

with col2:
    # 6. 선택된 구장의 상세 정보를 텍스트로도 깔끔하게 표시
    st.subheader("📋 경기장 상세 정보")
    for idx, row in filtered_df.iterrows():
        st.info(f"""
        **구단명:** {row['구단명']}  
        **홈구장:** {row['경기장']}  
        **주소:** {row['주소']}
        """)