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
        "과학": ["지권의 변화 (암석·판구조론)", "여러 가지 힘", "생물의 다양성", "빛과 파동"],
        "사회/역사": ["세계 다양한 지역의 생활", "인간과 사회화", "지도의 이해", "정치 과정과 시민 참여"],
        "정보": ["소프트웨어와 문제 해결", "알고리즘과 순서도", "기초 프로그래밍", "디지털 윤리"]
    },
    "중학교 2학년": {
        "국어": ["음운의 변동 기초", "담화의 개념과 구성", "문장의 짜임과 표현", "설명하는 글 쓰기"],
        "수학": ["유리수와 순환소수", "식의 계산 (지수법칙)", "연립일차방정식", "일차함수와 그래프"],
        "영어": ["과거진행형과 미래시제", "to부정사와 동명사", "비교급과 최상급", "현재완료 기초"],
        "과학": ["물질의 구성 (원자·이온)", "전기와 자기", "태양계", "식물과 에너지"],
        "사회/역사": ["삼국 시대의 발전", "고려의 성립과 발전", "조선의 건국과 문화", "인권과 헌법"],
        "정보": ["자료의 표현 (진법 변환)", "변수와 연산자", "조건문과 반복문", "피지컬 컴퓨팅"]
    },
    "중학교 3학년": {
        "국어": ["음운의 체계와 변동", "한글의 창제 원리", "논증하는 글 쓰기", "소설의 시점과 갈등"],
        "수학": ["제곱근과 실수", "다항식의 곱셈과 인수분해", "이차방정식", "이차함수와 그래프"],
        "영어": ["관계대명사 (who, which, that)", "분사구문 기초", "수동태", "가정법 과거"],
        "과학": ["화학 반응의 규칙과 에너지 변화", "기권과 날씨", "운동과 에너지", "생식과 유전"],
        "사회/역사": ["근현대사 (개항과 일제강점기)", "민주주의와 선거", "시장경제와 가격", "국제 사회와 외교"],
        "정보": ["리스트와 딕셔너리", "정렬 알고리즘", "함수와 모듈", "인공지능과 데이터"]
    },
    "고등학교 1학년": {
        "국어": ["음운의 변동 심화", "문법 요소 (피동·사동·높임)", "고전문학 (가사·시조)", "비문학 독해 (경제·과학)"],
        "수학": ["다항식의 연산과 나머지정리", "복소수와 이차방정식", "도형의 방정식 (직선·원)", "집합과 명제"],
        "영어": ["수능 빈출 어휘 Day 1~10", "관계사 심화 (what, 관계부사)", "분사와 분사구문", "모의고사 독해 (주제·빈칸)"],
        "과학": ["물질의 규칙성과 결합", "역학적 시스템 (자유낙하·포물선)", "생명 시스템 (세포·유전)", "환경과 에너지"],
        "사회/역사": ["인간, 사회, 환경과 행복", "자연환경과 인간", "인권 보장과 헌법", "시장경제와 금융"],
        "정보": ["IPv4 vs IPv6 및 IoT", "정렬·압축·암호 알고리즘", "파이썬 제어문과 함수", "Streamlit 웹 앱 제작"]
    },
    "고등학교 2학년": {
        "국어": ["언어와 매체 (품사·문장 성분)", "현대시·현대소설 심화", "독서 (인문·철학 지문)", "화법과 작문 (토론·설득)"],
        "수학": ["지수함수와 로그함수", "삼각함수", "수열 (등차·등비·시그마)", "함수의 극한과 연속 (수학Ⅱ)"],
        "영어": ["EBS 연계 어휘 암기", "도치·강조 구문", "장문 독해 및 순서 배열", "어법성 판단 기출"],
        "과학": ["물리학Ⅰ (역학과 에너지)", "화학Ⅰ (화학 반응식·몰)", "생명과학Ⅰ (유전과 염색체)", "지구과학Ⅰ (대기와 해양)"],
        "사회/역사": ["한국지리/세계지리 핵심", "생활과 윤리 (사상가 비교)", "사회·문화 (도표 분석)", "동아시아사 연표 정리"],
        "정보": ["데이터 분석 (Pandas)", "탐색 알고리즘 (이진·그래프)", "인공지능 모델 이해", "프로젝트 설계 및 배포"]
    },
    "고등학교 3학년": {
        "국어": ["수능특강/수능완성 독서 연계", "고전시가 필수 어휘", "문학 기출 선지 분석", "실전 모의고사 시간 배분"],
        "수학": ["미분법·적분법 킬러 유형", "확률과 통계 (경우의 수)", "기하 (이차곡선·벡터)", "평가원 기출 N제 풀이"],
        "영어": ["수능 필수 고난도 어휘", "빈칸 추론 및 문장 삽입", "실전 듣기 및 시간 관리", "연계 교재 변형 문제"],
        "과학": ["기출 고난도 유전/역학 풀이", "화학 양적 관계 집중 훈련", "지구과학 자료 해석", "실전 모의고사 오답 정리"],
        "사회/역사": ["윤리 사상가 키워드 암기", "사회문화 계층 도표 마스터", "한국사 필수 연표 복습", "기출 빈출 개념 정리"],
        "정보": ["데이터 시각화 프로젝트", "알고리즘 시간복잡도", "포트폴리오 코드 리팩토링", "실전 코딩 문제 풀이"]
    }
}


# ---------------------------------------------------------
# 2. 복습 스케줄 및 하트 생명력 계산 함수 (def, datetime, if-elif-else, for 사용)
# ---------------------------------------------------------
def create_review_schedule(study_date, subject, topic):
    """공부한 날짜 기준으로 복습 날짜, D-day, 상태 메시지를 계산합니다."""
    today = date.today()
    schedule = []

    for step, days in enumerate(review_intervals, start=1):
        target_date = study_date + timedelta(days=days)
        d_day = (target_date - today).days

        if d_day < 0:
            status = f"⚠️ 지남 ({abs(d_day)}일 지연)"
            tip = "지금 바로 기억 심폐소생술(CPR) 복습이 필요해요!"
        elif d_day == 0:
            status = "🔥 오늘 복습!"
            tip = "딱 오늘이 골든타임! 백지 복습 10분 투자하세요."
        elif d_day <= 2:
            status = f"⏳ 임박 (D-{d_day})"
            tip = "곧 복습할 차례예요. 가볍게 훑어볼 준비를 하세요."
        else:
            status = f"📅 예정 (D-{d_day})"
            tip = "아직 여유가 있어요. 차근차근 기다려 봅시다."

        schedule.append({
            "round": f"{step}차 복습 (+{days}일)",
            "subject": subject,
            "topic": topic,
            "date": target_date.strftime("%Y-%m-%d"),
            "status": status,
            "tip": tip,
            "d_day": d_day
        })

    return schedule


def calculate_heart_hp(study_date, recovered_count=0):
    """
    시간 경과에 따라 줄어드는 기본 하트(최대 5개)를 계산하고,
    복습 완료 체크 개수만큼 하트를 회복시킵니다.
    """
    days_passed = (date.today() - study_date).days

    if days_passed <= 0:
        base_hearts = 5
        msg = "방금 공부해서 기억 하트가 꽉 차 있어요! ✨"
    elif days_passed == 1:
        base_hearts = 4
        msg = "하루가 지나 하트가 1개 줄었어요. 1차 복습으로 채워보세요!"
    elif days_passed <= 3:
        base_hearts = 3
        msg = "기억이 서서히 사라지고 있어요. 빠른 복습이 필요해요!"
    elif days_passed <= 7:
        base_hearts = 2
        msg = "위험! 하트가 2개밖에 남지 않았어요!"
    elif days_passed <= 14:
        base_hearts = 1
        msg = "긴급 경고! 마지막 하트가 깜빡이고 있어요!"
    else:
        base_hearts = 0
        msg = "기억 하트가 모두 사라졌어요. 지금 바로 심폐소생술(CPR) 복습을 시작하세요!"

    # 복습을 완료한 개수만큼 하트 회복 (최대 5개)
    final_hearts = min(5, base_hearts + recovered_count)

    if recovered_count > 0 and final_hearts == 5:
        msg = "복습으로 기억 하트를 모두 회복했어요! 완벽한 장기 기억 상태! 🏆"
    elif recovered_count > 0:
        msg = f"복습 완료 효과로 하트가 +{recovered_count}개 회복되었어요! 💪"

    return final_hearts, days_passed, msg


# ---------------------------------------------------------
# 3. 화면 레이아웃 구성 (학교 칠판 헤더 + 알림장 UI)
# ---------------------------------------------------------
st.markdown("""
<div class="chalkboard-title">
    <h1>📋 에빙하우스 기억 생존 알림장</h1>
    <p>시간이 지날수록 줄어드는 기억 하트(❤️)를 주기적인 복습으로 지켜내세요!</p>
</div>
""", unsafe_allow_html=True)

with st.expander("📖 에빙하우스 망각곡선 규칙 설명 (클릭해서 보기)", expanded=False):
    st.markdown("""
    독일의 심리학자 **헤르만 에빙하우스(Hermann Ebbinghaus)**가 발견한 기억의 법칙입니다.
    배운 내용을 **복습하지 않으면** 시간이 지날수록 기억 하트(❤️)가 빠르게 사라집니다.
    * **20분 후:** 약 42% 망각 / **1일 후:** 약 67% 망각 / **1개월 후:** 약 79% 망각

    > **🎮 게임 규칙:** 공부한 지 며칠이 지났는지에 따라 하트가 자동으로 줄어듭니다.  
    > 아래 **복습 완료 체크**를 누르면 줄어든 하트를 다시 **회복(+1 ❤️)**시킬 수 있어요!
    """)

st.divider()

# [입력 영역] 학년 -> 과목 -> 단원 연동 선택
st.subheader("1️⃣ 오늘의 공부 기록하기")

col1, col2 = st.columns(2)
with col1:
    selected_grade = st.selectbox("학년을 선택하세요:", grades_list, index=3)
with col2:
    selected_subject = st.selectbox("과목을 선택하세요:", subjects_list)

topic_options = curriculum_data[selected_grade][selected_subject]
selected_topic = st.selectbox(f"[{selected_grade} {selected_subject}] 공부한 단원을 선택하세요:", topic_options)
study_date = st.date_input("공부한 날짜를 선택하세요 (과거 날짜로 바꿀수록 하트가 줄어들어요!):", value=date.today())

st.divider()

# 결과 화면 상태 저장
if "show_result" not in st.session_state:
    st.session_state.show_result = False

if st.button("기억 하트 & 복습 알림장 확인하기 🚀"):
    st.session_state.show_result = True
    st.session_state.saved_grade = selected_grade
    st.session_state.saved_subject = selected_subject
    st.session_state.saved_topic = selected_topic
    st.session_state.saved_date = study_date

# 결과 영역 (체크박스를 눌러도 사라지지 않음)
if st.session_state.show_result:
    s_grade = st.session_state.saved_grade
    s_subject = st.session_state.saved_subject
    s_topic = st.session_state.saved_topic
    s_date = st.session_state.saved_date

    review_list = create_review_schedule(s_date, s_subject, s_topic)

    # 현재 체크된 복습 개수 먼저 집계 (하트 회복에 반영)
    completed_count = 0
    for idx in range(len(review_list)):
        chk_key = f"check_{s_grade}_{s_subject}_{s_topic}_{s_date}_{idx}"
        if st.session_state.get(chk_key, False):
            completed_count += 1

    hearts, days_passed, hp_message = calculate_heart_hp(s_date, completed_count)

    # 하트 문자열 생성 (채워진 하트 + 빈 하트)
    heart_icons = "❤️" * hearts + "🤍" * (5 - hearts)

    # 1) 게임 생명력(하트) 상태창 출력
    st.markdown(f"""
    <div class="hp-box">
        <div class="hp-label">[{s_grade} {s_subject}] '{s_topic}' 기억 생명력 (경과: {max(0, days_passed)}일)</div>
        <div class="hearts-display">{heart_icons}</div>
        <div style="font-size: 0.95rem; color: #333;">{hp_message}</div>
    </div>
    """, unsafe_allow_html=True)

    if hearts <= 1:
        st.error("🚨 위험 상태! 지금 바로 복습하지 않으면 기억이 완전히 사라집니다.")
    elif hearts <= 3:
        st.warning("⚡ 주의 상태! 체크리스트에서 복습을 완료해 하트를 회복하세요.")
    else:
        st.success("🌟 안전 상태! 기억력이 아주 건강하게 유지되고 있습니다.")

    st.divider()

    # 2) 복습 일정 표 출력
    st.subheader("2️⃣ 맞춤형 자동 복습 일정표")
    table_md = "| 복습 회차 | 예정 날짜 | 현재 상태 | 학습 팁 |\n| :---: | :---: | :---: | :--- |\n"
    for item in review_list:
        table_md += f"| **{item['round']}** | {item['date']} | {item['status']} | {item['tip']} |\n"
    st.markdown(table_md)

    # 3) 복습 완료 체크리스트 (체크 시 하트가 실시간 회복!)
    st.subheader("3️⃣ 복습 완료 체크 (체크 시 하트 +1 ❤️)")
    for idx, item in enumerate(review_list):
        chk_key = f"check_{s_grade}_{s_subject}_{s_topic}_{s_date}_{idx}"
        st.checkbox(
            f"{item['round']} ({item['date']}) - {s_subject}: {item['topic']}",
            key=chk_key
        )

    st.caption(f"현재 복습 달성률: {completed_count} / {len(review_list)} 완료")
    if completed_count == len(review_list):
        st.balloons()
        st.success("🎉 모든 복습 퀘스트 클리어! 이제 완벽한 장기 기억이에요!")

    # 4) 오늘 복습 알림 박스
    today_reviews = [r for r in review_list if r["d_day"] == 0]
    if today_reviews:
        st.info(f"🔔 **오늘 알림:** '{s_topic}'의 **{today_reviews[0]['round']}** 날입니다! 지금 바로 5분만 복습해 보세요.")
