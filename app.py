import streamlit as st
import pandas as pd
from datetime import datetime

# 1. 페이지 기본 설정 및 제목
st.set_page_config(page_title="자습실 좌석 배치도", layout="centered") # 좁은 화면에서도 안 깨지게 centered 모드로 변경

# 웹페이지 예쁘게 디자인하기 위한 CSS 코드
st.markdown("""
    <style>
    .section-title {
        font-weight: bold;
        font-size: 18px;
        color: #1E1E2F;
        margin-top: 20px;
        margin-bottom: 10px;
        padding-bottom: 5px;
        border-bottom: 2px solid #5A5F73;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🏫 우리 학교 자습실 실시간 키오스크")
st.write("실제 자습실 구조와 동일한 배치도입니다. 원하는 좌석을 터치해 주세요.")

st.markdown("---")

# 2. 데이터 보관소 설정 (1번 ~ 22번 좌석 생성)
if 'seats' not in st.session_state:
    st.session_state.seats = {f"좌석 {i}": 0 for i in range(1, 23)}

if 'total_visitors' not in st.session_state:
    st.session_state.total_visitors = 0

if 'no_seat_count' not in st.session_state:
    st.session_state.no_seat_count = 0

# 3. 상단 현황판
stat_col1, stat_col2, stat_col3 = st.columns(3)
current_users = sum(st.session_state.seats.values())
empty_seats = 22 - current_users

with stat_col1:
    st.metric(label="🟢 빈 좌석", value=f"{empty_seats} 석 / 22석")
with stat_col2:
    st.metric(label="👥 누적 이용자 (오늘)", value=f"{st.session_state.total_visitors} 명")
with stat_col3:
    st.metric(label="🚨 자리 없어 돌아간 인원", value=f"{st.session_state.no_seat_count} 명")

st.markdown("---")

# 좌석 클릭 처리 함수
def select_seat(seat_num):
    seat_name = f"좌석 {seat_num}"
    if st.session_state.seats[seat_name] == 0:
        st.session_state.seats[seat_name] = 1
        st.session_state.total_visitors += 1
        st.toast(f"{seat_name} 입실 처리 완료!")
    else:
        st.session_state.seats[seat_name] = 0
        st.toast(f"{seat_name} 퇴실 처리 완료!")
    st.rerun()

# 4. 자습실 공간 배치도 (손그림 위 ➡️ 아래 순서 배치)

# 🌅 1. 창밖 테라스 (1~2번)
st.markdown('<div class="section-title">☕ 창밖 테라스 (1~2번)</div>', unsafe_allow_html=True)
terrace_cols = st.columns(2)
for idx, i in enumerate([1, 2]):
    status = st.session_state.seats[f"좌석 {i}"]
    btn_label = f"🟢 좌석 {i} (빈자리)" if status == 0 else f"🔴 좌석 {i}\n(이용 중)"
    with terrace_cols[idx]:
        if st.button(btn_label, key=f"seat_{i}", use_container_width=True):
            select_seat(i)

# 🪟 2. 창문 쪽 벽면 (3~6번)
st.markdown('<div class="section-title">🪟 창문 쪽 벽면 (3~6번)</div>', unsafe_allow_html=True)
window_cols = st.columns(4)
for idx, i in enumerate([3, 4, 5, 6]):
    status = st.session_state.seats[f"좌석 {i}"]
    btn_label = f"🟢 좌석 {i}" if status == 0 else f"🔴 좌석 {i}\n(이용 중)"
    with window_cols[idx]:
        if st.button(btn_label, key=f"seat_{i}", use_container_width=True):
            select_seat(i)

# 👈 3. 왼쪽 벽면 (7~9번)
st.markdown('<div class="section-title">👈 왼쪽 벽면 (7~9번)</div>', unsafe_allow_html=True)
left_cols = st.columns(3)
for idx, i in enumerate([7, 8, 9]):
    status = st.session_state.seats[f"좌석 {i}"]
    btn_label = f"🟢 좌석 {i}" if status == 0 else f"🔴 좌석 {i}\n(이용 중)"
    with left_cols[idx]:
        if st.button(btn_label, key=f"seat_{i}", use_container_width=True):
            select_seat(i)

# 🏫 4. 중앙 책상 (10~13번, 2열 2열 구조)
st.markdown('<div class="section-title">🏫 중앙 책상 (10~13번)</div>', unsafe_allow_html=True)
center_row1 = st.columns(2)
center_row2 = st.columns(2)

# 10, 11번 (위쪽 열)
for idx, i in enumerate([10, 11]):
    status = st.session_state.seats[f"좌석 {i}"]
    btn_label = f"🟢 좌석 {i}" if status == 0 else f"🔴 좌석 {i}\n(이용 중)"
    with center_row1[idx]:
        if st.button(btn_label, key=f"seat_{i}", use_container_width=True):
            select_seat(i)
# 12, 13번 (아래쪽 열)
for idx, i in enumerate([12, 13]):
    status = st.session_state.seats[f"좌석 {i}"]
    btn_label = f"🟢 좌석 {i}" if status == 0 else f"🔴 좌석 {i}\n(이용 중)"
    with center_row2[idx]:
        if st.button(btn_label, key=f"seat_{i}", use_container_width=True):
            select_seat(i)

# 👉 5. 오른쪽 벽면 (14~18번)
# 손그림의 특징을 살려, 14번을 조금 떨어뜨려 놓고 15~18번을 나란히 배치했습니다.
st.markdown('<div class="section-title">👉 오른쪽 벽면 (14~18번)</div>', unsafe_allow_html=True)
right_col_14 = st.columns([1, 3]) # 14번만 왼쪽에 두고 우측을 비워 둡니다.
status_14 = st.session_state.seats["좌석 14"]
btn_label_14 = f"🟢 좌석 14" if status_14 == 0 else f"🔴 좌석 14\n(이용 중)"
with right_col_14[0]:
    if st.button(btn_label_14, key="seat_14", use_container_width=True):
        select_seat(14)

right_cols_others = st.columns(4) # 15, 16, 17, 18번 가로 배치
for idx, i in enumerate([15, 16, 17, 18]):
    status = st.session_state.seats[f"좌석 {i}"]
    btn_label = f"🟢 좌석 {i}" if status == 0 else f"🔴 좌석 {i}\n(이용 중)"
    with right_cols_others[idx]:
        if st.button(btn_label, key=f"seat_{i}", use_container_width=True):
            select_seat(i)

# 🚪 6. 문 쪽 벽면 (19~22번)
st.markdown('<div class="section-title">🚪 문 쪽 벽면 (19~22번)</div>', unsafe_allow_html=True)
door_cols = st.columns(4)
for idx, i in enumerate([19, 20, 21, 22]):
    status = st.session_state.seats[f"좌석 {i}"]
    btn_label = f"🟢 좌석 {i}" if status == 0 else f"🔴 좌석 {i}\n(이용 중)"
    with door_cols[idx]:
        if st.button(btn_label, key=f"seat_{i}", use_container_width=True):
            select_seat(i)

st.markdown("---")

# 5. 피드백 이탈 기록 버튼
st.subheader("🚨 자리가 없어서 돌아가나요?")
if st.button("❌ 자리가 없어요 (이탈 기록)", use_container_width=True):
    st.session_state.no_seat_count += 1
    current_time = datetime.now().strftime('%H:%M:%S')
    st.error(f"기록되었습니다. ({current_time}) 이용에 불편을 드려 죄송합니다.")

st.markdown("---")

# 6. 보고서용 관리 데이터 확인 창
with st.expander("📊 [보고서용] 누적 데이터 표 확인하기"):
    st.write(f"📈 **오늘 누적 총 이용자 수:** {st.session_state.total_visitors} 명")
    st.write(f"📉 **자리가 없어 돌아간 이탈 학생 수:** {st.session_state.no_seat_count} 명")
    seat_df = pd.DataFrame(
        [{"좌석 번호": k, "현재 상태": "🔴 이용 중" if v == 1 else "🟢 빈 자리"} for k, v in st.session_state.seats.items()]
    )
    st.dataframe(seat_df, use_container_width=True)