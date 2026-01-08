import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)


# streamlit_app.py
# ------------------------------------------------------------
# Streamlit "단일 페이지 치트시트" 예시 모음
# - 한 페이지 안에서 Streamlit에서 자주 쓰는 요소(위젯/레이아웃/시각화/상태표시 등)를
#   최대한 폭넓게 보여주는 데 목적이 있습니다.
# - 학습을 돕기 위해 각 섹션마다 주석(각주처럼 설명)을 자세히 달았습니다.
# ------------------------------------------------------------

import time  # [각주] 로딩/프로그레스 데모에서 sleep을 쓰기 위해 사용
import numpy as np  # [각주] 예제용 랜덤 데이터 생성
import pandas as pd  # [각주] DataFrame 예시를 만들기 위해 사용
import streamlit as st  # [각주] Streamlit 핵심 라이브러리
import matplotlib.pyplot as plt  # [각주] st.pyplot() 예시용
import altair as alt  # [각주] st.altair_chart() 예시용


# ============================================================
# 0) 페이지 기본 설정
# ============================================================
st.set_page_config(
    page_title="Streamlit 단일 페이지 요소 모음",
    page_icon="🧩",
    layout="wide",  # [각주] wide: 화면을 넓게 사용(표/차트 보기 좋음)
    initial_sidebar_state="expanded",
)

st.title("🧩 Streamlit 단일 페이지 요소(위젯/레이아웃/시각화) 예시 모음")
st.caption("한 페이지에서 Streamlit의 대표 요소들을 빠르게 훑어볼 수 있도록 구성한 데모입니다.")


# ============================================================
# 1) 샘플 데이터 준비 (여러 섹션에서 재사용)
# ============================================================
# [각주] 위젯 결과에 따라 갱신되는 예시를 만들기 위해, 고정된 시드로 랜덤 데이터를 생성합니다.
np.random.seed(42)

df = pd.DataFrame(
    {
        "x": np.arange(1, 21),
        "y": np.random.randint(10, 100, 20),
        "group": np.random.choice(["A", "B", "C"], 20),
    }
)

# [각주] 차트(라인/바/에어리어) 예시를 위해 간단한 시계열 형태 데이터도 준비합니다.
ts = pd.DataFrame(
    np.random.randn(50, 3),
    columns=["alpha", "beta", "gamma"],
)


# ============================================================
# 2) 사이드바(Sidebar) 요소들
# ============================================================
st.sidebar.header("🔧 사이드바 컨트롤(예시)")
st.sidebar.write("사이드바는 전역 옵션/필터를 두기 좋습니다.")

# [각주] selectbox: 한 가지 선택
theme = st.sidebar.selectbox("테마(표시용)", ["기본", "미니멀", "리치"])

# [각주] slider: 범위/값 선택
n_rows = st.sidebar.slider("표에 보여줄 행 수", min_value=5, max_value=len(df), value=10)

# [각주] multiselect: 복수 선택
groups = st.sidebar.multiselect("그룹 필터", ["A", "B", "C"], default=["A", "B", "C"])

# [각주] checkbox: True/False 옵션
show_raw = st.sidebar.checkbox("원본 데이터(df) 섹션 펼치기", value=True)

# [각주] 텍스트 입력: 간단한 검색어/라벨 등
keyword = st.sidebar.text_input("검색 키워드(데모)", value="")

# [각주] 필터 적용
filtered_df = df[df["group"].isin(groups)].head(n_rows)


# ============================================================
# 3) 레이아웃(Columns / Tabs / Expander / Container)
# ============================================================
st.subheader("📐 레이아웃 요소: Columns / Tabs / Expander / Container")

col1, col2, col3 = st.columns([1.2, 1.2, 1.6])  # [각주] 컬럼 폭 비율 지정 가능
with col1:
    st.info("Columns: 화면을 가로로 분할합니다.")
    st.metric("예시 Metric", value="128", delta="+7")  # [각주] KPI 표시(값/증감)

with col2:
    st.success("Expander: 내용을 접었다 펼 수 있어요.")
    with st.expander("여기를 펼쳐보세요 (expander)", expanded=False):
        st.write("Expander 내부에 어떤 요소든 넣을 수 있습니다.")
        st.code("st.expander('title')", language="python")

with col3:
    st.warning("Container: 특정 구역을 묶어서 구성할 수 있어요.")
    with st.container(border=True):  # [각주] border=True로 시각적 구분
        st.write("컨테이너 안에 텍스트/차트/버튼 등을 모아둘 수 있습니다.")
        st.progress(0.35)  # [각주] 진행률 바(0~1 또는 0~100)

tabs = st.tabs(["텍스트/미디어", "입력 위젯", "데이터/차트", "상태/고급 UI"])
# [각주] 탭: 한 페이지에서 섹션을 깔끔하게 나눌 때 유용


# ============================================================
# 4) 탭 1: 텍스트/미디어 요소
# ============================================================
with tabs[0]:
    st.subheader("📝 텍스트/미디어 요소들")

    # [각주] 다양한 텍스트 출력 방식
    st.write("st.write(): 가장 범용적인 출력(문자/숫자/표/객체 등).")
    st.text("st.text(): 고정폭 텍스트(줄바꿈 포함)")

    # [각주] Markdown/LaTeX
    st.markdown(
        """
### Markdown 예시
- **굵게**, *기울임*, `코드`
- 링크/리스트/표 등 다양한 문법 지원

수식(LaTeX) 예시:  
\\[
y = ax + b
\\]
        """
    )

    st.latex(r"\sum_{i=1}^{n} i = \frac{n(n+1)}{2}")  # [각주] LaTeX 전용 출력

    # [각주] 코드 블록
    st.code(
        """def hello():
    return "Hello Streamlit!"
""",
        language="python",
    )

    # [각주] 캡션/주석 스타일
    st.caption("st.caption(): 작은 보조 설명에 좋아요.")

    # [각주] 알림/메시지 박스
    st.info("st.info(): 정보 메시지")
    st.success("st.success(): 성공 메시지")
    st.warning("st.warning(): 경고 메시지")
    st.error("st.error(): 에러 메시지")

    # [각주] 이미지/오디오/비디오
    # - 외부 파일이 없어도 돌아가도록, numpy로 간단한 이미지를 만들어 표시합니다.
    img = (np.random.rand(200, 300, 3) * 255).astype(np.uint8)
    st.image(img, caption="st.image(): 예제 이미지(랜덤 생성)", use_container_width=True)

    # [각주] 오디오/비디오는 파일/URL이 필요합니다.
    st.write("오디오/비디오: 파일/URL이 있으면 `st.audio()`, `st.video()`로 재생 가능")


# ============================================================
# 5) 탭 2: 입력 위젯 요소(인터랙션)
# ============================================================
with tabs[1]:
    st.subheader("🎛️ 입력 위젯 요소들(인터랙션)")

    # [각주] 버튼
    if st.button("버튼 클릭( st.button )"):
        st.toast("버튼이 눌렸어요! (st.toast)", icon="✅")  # [각주] 토스트 알림

    # [각주] 체크박스
    agree = st.checkbox("체크박스( st.checkbox )", value=False)

    # [각주] 라디오 버튼(단일 선택)
    choice = st.radio("라디오( st.radio )", ["옵션 1", "옵션 2", "옵션 3"], horizontal=True)

    # [각주] 셀렉트박스(단일 선택) / 멀티셀렉트(복수 선택)
    one = st.selectbox("셀렉트박스( st.selectbox )", ["사과", "바나나", "체리"])
    many = st.multiselect("멀티셀렉트( st.multiselect )", ["빨강", "초록", "파랑"], default=["빨강"])

    # [각주] 슬라이더 / 범위 슬라이더
    val = st.slider("슬라이더( st.slider )", 0, 100, 35)
    rng = st.slider("범위 슬라이더", 0, 100, (20, 80))

    # [각주] 텍스트 입력/영역, 숫자 입력
    name = st.text_input("텍스트 입력( st.text_input )", value="켈리")
    memo = st.text_area("텍스트 영역( st.text_area )", value="여기에 긴 글을 적을 수 있어요.", height=100)
    num = st.number_input("숫자 입력( st.number_input )", min_value=0, max_value=100, value=10, step=1)

    # [각주] 날짜/시간 입력
    date = st.date_input("날짜 선택( st.date_input )")
    t = st.time_input("시간 선택( st.time_input )")

    # [각주] 색상 선택
    color = st.color_picker("색상 선택( st.color_picker )", value="#00A3FF")

    # [각주] 파일 업로더
    uploaded = st.file_uploader("파일 업로드( st.file_uploader )", type=["csv", "txt", "png", "jpg"])

    # [각주] 폼(Form): 여러 입력을 한 번에 제출하고 싶을 때 사용
    with st.form("demo_form"):
        st.write("Form 내부 입력들은 **제출 버튼**을 눌러야 반영됩니다.")
        f_topic = st.text_input("주제", value="Streamlit 위젯 학습")
        f_level = st.select_slider("난이도", options=["하", "중", "상"], value="중")
        submitted = st.form_submit_button("폼 제출")

    # [각주] 결과 요약 표시
    st.divider()
    st.write("### 현재 입력 값 요약")
    st.json(
        {
            "agree": agree,
            "choice": choice,
            "one": one,
            "many": many,
            "val": val,
            "range": list(rng),
            "name": name,
            "memo_preview": memo[:50] + ("..." if len(memo) > 50 else ""),
            "num": num,
            "date": str(date),
            "time": str(t),
            "color": color,
            "theme(from sidebar)": theme,
            "keyword(from sidebar)": keyword,
            "form_submitted": submitted,
            "form_topic": f_topic,
            "form_level": f_level,
            "uploaded_file": uploaded.name if uploaded else None,
        }
    )


# ============================================================
# 6) 탭 3: 데이터 표시 / 차트
# ============================================================
with tabs[2]:
    st.subheader("📊 데이터 표시 / 차트 요소들")

    # [각주] DataFrame 표시(정적/인터랙티브)
    st.write("#### st.dataframe(): 스크롤/정렬 가능한 인터랙티브 표")
    st.dataframe(filtered_df, use_container_width=True)

    st.write("#### st.table(): 정적인 표(간단히 보여줄 때)")
    st.table(filtered_df)

    # [각주] st.json(): JSON 형태 출력
    st.write("#### st.json(): 딕셔너리/JSON 보기 좋게 출력")
    st.json({"rows": len(filtered_df), "groups": groups})

    st.divider()

    # [각주] 기본 차트: line/bar/area
    st.write("#### 기본 차트( st.line_chart / st.bar_chart / st.area_chart )")
    st.line_chart(ts)   # [각주] DataFrame을 바로 차트로
    st.bar_chart(ts)    # [각주] 빠르게 비교 막대
    st.area_chart(ts)   # [각주] 면적 차트

    st.divider()

    # [각주] Matplotlib 차트: 커스터마이징이 필요할 때
    st.write("#### Matplotlib( st.pyplot )")
    fig, ax = plt.subplots()
    ax.plot(df["x"], df["y"])
    ax.set_title("Matplotlib 라인 차트 예시")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    st.pyplot(fig, use_container_width=True)

    st.divider()

    # [각주] Altair 차트: 선언형 시각화(대화형 툴팁 등)
    st.write("#### Altair( st.altair_chart )")
    chart = (
        alt.Chart(df)
        .mark_circle(size=80)
        .encode(
            x="x",
            y="y",
            color="group",
            tooltip=["x", "y", "group"],
        )
        .interactive()
    )
    st.altair_chart(chart, use_container_width=True)


# ============================================================
# 7) 탭 4: 상태/고급 UI (spinner, progress, toast, empty, chat 등)
# ============================================================
with tabs[3]:
    st.subheader("⏳ 상태 표시 / 고급 UI 요소들")

    # [각주] Spinner: 처리 중 표시(시간이 걸리는 작업에 유용)
    if st.button("스피너/프로그레스 데모 실행"):
        with st.spinner("작업 중... (st.spinner)"):
            prog = st.progress(0)  # [각주] progress 객체로 업데이트 가능
            status = st.empty()    # [각주] 빈 영역(placeholder)을 만들어서, 반복 업데이트에 사용
            for i in range(1, 101):
                time.sleep(0.01)
                prog.progress(i)
                status.write(f"진행률: {i}%")
        st.success("완료!")

    st.divider()

    # [각주] 다운로드 버튼: 생성한 텍스트/파일을 내려받게 할 때 사용
    sample_text = "Streamlit 다운로드 버튼 예시입니다.\n학습용 텍스트를 내려받을 수 있어요."
    st.download_button(
        label="텍스트 다운로드( st.download_button )",
        data=sample_text.encode("utf-8"),
        file_name="sample.txt",
        mime="text/plain",
    )

    st.divider()

    # [각주] 세션 상태(Session State): 앱 리렌더링 간에도 값을 유지
    st.write("#### 세션 상태( st.session_state ) 카운터 예시")
    if "count" not in st.session_state:
        st.session_state.count = 0  # [각주] 최초 실행 시 초기화

    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("➕ 증가"):
            st.session_state.count += 1
    with c2:
        if st.button("➖ 감소"):
            st.session_state.count -= 1
    with c3:
        if st.button("🔄 초기화"):
            st.session_state.count = 0

    st.write(f"현재 카운트: **{st.session_state.count}**")

    st.divider()

    # [각주] 채팅 UI(간단 데모): Streamlit의 chat 요소
    st.write("#### 채팅 UI( st.chat_message / st.chat_input ) 간단 데모")
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "assistant", "content": "안녕하세요! 여기는 채팅 UI 데모입니다."}
        ]

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    user_msg = st.chat_input("메시지를 입력해보세요(데모)")
    if user_msg:
        st.session_state.messages.append({"role": "user", "content": user_msg})
        st.session_state.messages.append({"role": "assistant", "content": f"에코: {user_msg}"})


# ============================================================
# 8) 원본 데이터 섹션(옵션)
# ============================================================
st.divider()
if show_raw:
    st.subheader("🧾 원본 데이터(df) 보기(사이드바 체크박스에 따라 표시)")
    st.dataframe(df, use_container_width=True)

st.caption("끝! 필요하면 '원하는 요소만 남긴 버전'으로도 정리해드릴게요.")
