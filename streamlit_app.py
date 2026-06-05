import streamlit as st

# 1. 앱 제목 설정
st.title("🎬 영화관 세트 메뉴 조합기")
st.write("원하는 팝콘과 음료를 선택하면 메뉴가 완성됩니다!")

# 2. 원본 옵션 데이터 (그대로 유지)
popcorn_options = ["기본", "카라멜", "어니언"]
drink_options = ["생수", "탄산음료"]

# 3. 사이드바 또는 메인 화면에 선택 박스 배치
st.subheader("🍿 옵션 선택")
selected_popcorn = st.selectbox("팝콘 종류를 선택하세요", popcorn_options)
selected_drink = st.selectbox("음료 종류를 선택하세요", drink_options)

st.divider()

# 4. 원본 반복문 로직을 활용한 결과 출력
# 사용자가 선택한 값과 일치하는 순간을 찾아 화면에 강조해 줍니다.
st.subheader("🛒 선택하신 메뉴")

for popcorn in popcorn_options:
    for drink in drink_options:
        if popcorn == selected_popcorn and drink == selected_drink:
            # st.success를 활용해 선택된 조합을 예쁘게 강조합니다.
            st.success(f"🎉 주문하신 메뉴: **{popcorn} 팝콘 + {drink} 세트**")
