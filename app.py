import streamlit as st
from datetime import date, timedelta

# ---------------------------------------------------------
# 0. 페이지 설정 및 학교 알림장·게임 테마 CSS 적용
# ---------------------------------------------------------
st.set_page_config(
    page_title="에빙하우스 기억 생존 알림장",
    page_icon="🎮",
    layout="centered"
)

custom_css = """
<style>
/* 전체 배경: 은은한 학교 공책(모눈종이) 패턴 */
.stApp {
    background-color: #fdfbf7;
    background-image:
        linear-gradient(#e5e0d5 1px, transparent 1px),
        linear-gradient(90deg, #e5e0d5 1px, transparent 1px);
    background-size: 24px 24px;
}

/* 메인 제목: 학교 초록 칠판 느낌 */
.chalkboard-title {
    background-color: #2f5d42;
    color: #ffffff;
    padding: 20px 24px;
    border-radius: 12px;
    border: 6px solid #8b5a2b;
    text-align: center;
    box-shadow: 0 4px 10px rgba(0, 0, 0, 0.15);
    margin-bottom: 18px;
}
.chalkboard-title h1 {
    color: #fffbe6;
    font-size: 1.8rem;
    margin: 0;
}
.chalkboard-title p {
    color: #e6f2ea;
    font-size: 0.95rem;
    margin: 8px 0 0 0;
}

/* 하트 생명력 카드: 게임 상태창 느낌 */
.hp-box {
    background-color: #fffaf0;
    border: 3px solid #2f5d42;
    border-radius: 14px;
    padding: 18px;
    text-align: center;
    box-shadow: 4px 4px 0px #2f5d42;
    margin-bottom: 16px;
}
.hearts-display {
    font-size: 2.3rem;
    letter-spacing: 6px;
    margin: 10px 0;
}
.hp-label {
    font-weight: bold;
    color: #2f5d42;
    font-size: 1.05rem;
}

/* 표 가독성 개선 */
table {
    background-color: #ffffff;
    border-radius: 8px;
    overflow: hidden;
}
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)


# ---------------------------------------------------------
# 1. 학년별·과목별 추천 단원 데이터 정의 (리스트, 딕셔너리 사용)
# ---------------------------------------------------------
grades_list = ["중학교 1학년", "중학교 2학년", "중학교 3학년", "고등학교 1학년", "고등학교 2학년", "고등학교 3학년"]
subjects_list = ["국어", "수학", "영어", "과학", "사회/역사", "정보"]
review_intervals = [1, 3, 7, 14, 30]

curriculum_data = {
    "중학교 1학년": {
        "국어": ["품사의 종류와 특성", "시적 화자와 운율", "단어의 형성", "요약하며 읽기"],
        "수학": ["소인수분해", "정수와 유리수", "문자와 식 (일차방정식)", "기본 도형과 작도"],
        "영어": ["be동사와 일반동사", "현재진행형", "기본 영단어 Day 1~5", "조동사 (can, will)"],
        "과학": ["지권의 변화 (암석·판구조론)", "
