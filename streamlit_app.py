import streamlit as st

# 1. 메뉴 및 가격 데이터 정의
menu = ["아메리카노", "카페라떼", "초코라떼"]
price = [3000, 3500, 4000]

# 2. 웹 앱 타이틀 및 헤더
st.title("☕ 미니 카페 키오스크")
st.markdown("원하시는 메뉴를 선택하고 주문 버튼을 눌러주세요.")

# 3. 메뉴판 화면에 예쁘게 띄우기
st.subheader("📋 MENU")
for i in range(len(menu)):
    # st.write를 사용하면 화면에 텍스트가 출력됩니다.
    st.write(f"**{i+1}. {menu[i]}** — {price[i]:,}원")

st.write("---") # 구분선

# 4. 사용자 입력 받기 (드롭다운 선택 상자)
# 사용자가 고르기 편하게 '1. 아메리카노 (3,000원)' 형태로 옵션을 만들어 줍니다.
menu_options = [f"{i+1}. {menu[i]} ({price[i]:,}원)" for i in range(len(menu))]
choice = st.selectbox("메뉴를 선택하세요", menu_options)

# 5. 주문하기 버튼 및 결과 처리
if st.button("주문하기", type="primary"):
    # 사용자가 선택한 문장에서 인덱스(몇 번째 메뉴인지)를 찾아냅니다.
    selected_index = menu_options.index(choice)
    chosen_menu = menu[selected_index]
    
    # 초록색 성공 박스로 주문 완료 메시지를 띄워줍니다.
    st.success(f"🎉 아이스 {chosen_menu} 주문이 완료되었습니다!")