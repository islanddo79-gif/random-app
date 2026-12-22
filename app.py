# ---------------------------------------------------------
# 3. 화면 레이아웃 구성 (st.session_state 적용 부분)
# ---------------------------------------------------------
# (위쪽 제목, 설명, 학년/과목/단원 선택 코드는 기존과 동일)

# 결과 화면을 보여줄지 기억하는 변수 초기화
if "show_result" not in st.session_state:
    st.session_state.show_result = False

# [결과 영역] 버튼을 누르면 show_result를 True로 저장
if st.button("복습 스케줄 & 기억 HP 확인하기 🚀"):
    st.session_state.show_result = True
    # 버튼을 새로 누를 때마다 현재 선택값을 저장
    st.session_state.saved_grade = selected_grade
    st.session_state.saved_subject = selected_subject
    st.session_state.saved_topic = selected_topic
    st.session_state.saved_date = study_date

# show_result가 True인 동안에는 체크박스를 눌러도 화면이 사라지지 않음!
if st.session_state.show_result:
    s_grade = st.session_state.saved_grade
    s_subject = st.session_state.saved_subject
    s_topic = st.session_state.saved_topic
    s_date = st.session_state.saved_date

    hp, hp_message = calculate_memory_hp(s_date)
    review_list = create_review_schedule(s_date, s_subject, s_topic)

    # 1) 현재 기억 생명력(HP) 게이지 출력
    st.subheader(f"❤️ [{s_grade} {s_subject}] '{s_topic}' 기억 생명력(HP): {hp}%")
    st.progress(hp)

    if hp <= 25:
        st.error(hp_message)
    elif hp <= 60:
        st.warning(hp_message)
    else:
        st.success(hp_message)

    st.divider()

    # 2) 복습 일정 표 출력
    st.subheader("2️⃣ 맞춤형 자동 복습 일정표")
    table_md = "| 복습 회차 | 예정 날짜 | 현재 상태 | 학습 팁 |\n| :---: | :---: | :---: | :--- |\n"
    for item in review_list:
        table_md += f"| **{item['round']}** | {item['date']} | {item['status']} | {item['tip']} |\n"
    st.markdown(table_md)

    # 3) 복습 완료 체크리스트 (각 체크박스에 고유 key 부여)
    st.subheader("3️⃣ 복습 완료 체크")
    completed_count = 0
    for idx, item in enumerate(review_list):
        is_checked = st.checkbox(
            f"{item['round']} ({item['date']}) - {s_subject}: {item['topic']}",
            key=f"check_{s_grade}_{s_subject}_{s_topic}_{s_date}_{idx}"
        )
        if is_checked:
            completed_count += 1

    # 체크한 개수에 따라 완료율 표시
    st.caption(f"현재 복습 달성률: {completed_count} / {len(review_list)} 완료")
    if completed_count == len(review_list):
        st.balloons()
        st.success("🎉 모든 복습 주기를 완료했습니다! 이제 완벽한 장기 기억이에요!")

    # 4) 오늘 복습 알림 박스
    today_reviews = [r for r in review_list if r["d_day"] == 0]
    if today_reviews:
        st.info(f"🔔 **오늘 알림:** '{s_topic}'의 **{today_reviews[0]['round']}** 날입니다! 지금 바로 5분만 복습해 보세요.")
