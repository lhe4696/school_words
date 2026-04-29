import os
from io import StringIO

import pandas as pd
import streamlit as st


# =========================================================
# 초등 눈높이 사전 Streamlit 앱
# - CSV 컬럼명: 단어, 쉬운뜻, 예문1, 예문2
# - CSV 파일을 앱 폴더에 넣으면 우선 사용
# - 없으면 아래 Google Drive 직접 다운로드 링크에서 불러오기 시도
# =========================================================

CSV_FILE_NAME = "school_curriculum_2000words_clean.csv"
DOWNLOAD_URL = "https://drive.google.com/uc?export=download&id=1-8XChyMenHGCpl0Osxn2EUXaCKNwDeN_"


SAMPLE_DICTIONARY = {
    "사랑": {
        "설명": "누군가를 아주 많이 아끼고 좋아해서, 행복하게 해주고 싶고 함께 있고 싶은 따뜻한 마음이에요.",
        "예문": [
            "엄마는 나를 언제나 사랑해 주셔서 감사해요.",
            "강아지를 사랑하는 마음으로 매일 쓰다듬어 주었어요.",
        ],
    },
    "용기": {
        "설명": "무섭거나 어려운 일이 있어도 '할 수 있어!' 하고 마음을 굳게 먹고 도전하는 힘이에요.",
        "예문": [
            "발표하는 것이 떨렸지만, 용기를 내어 손을 들었어요.",
            "넘어져도 아픈 것을 참고 다시 일어나는 데는 용기가 필요해요.",
        ],
    },
    "행복": {
        "설명": "마음이 아주 기쁘고 즐거워서 '와, 정말 좋다!' 하고 느끼는 좋은 감정이에요.",
        "예문": [
            "친구가 생일 선물로 책을 줘서 정말 행복했어요.",
            "따뜻한 햇살 아래에서 좋아하는 노래를 들으니 행복했어요.",
        ],
    },
    "친구": {
        "설명": "함께 놀고 이야기하고 서로 돕는 소중한 사람이에요.",
        "예문": [
            "학교 끝나고 친구랑 같이 축구했어요.",
            "친구가 슬퍼할 때 함께 위로해 주었어요.",
        ],
    },
    "행성": {
        "설명": "태양 같은 별 주위를 도는 아주 큰 공 모양의 천체예요. 지구도 행성이에요.",
        "예문": [
            "지구는 우리가 살고 있는 행성이에요.",
            "과학 시간에 태양계의 여러 행성을 배웠어요.",
        ],
    },
    "도전": {
        "설명": "어렵거나 처음 해보는 일에 용기를 내어 시도하는 것을 말해요.",
        "예문": [
            "나는 자전거 타기에 도전했어요.",
            "새로운 문제에 도전하는 것은 신나는 일이에요.",
        ],
    },
}


st.set_page_config(
    page_title="초등 눈높이 사전",
    page_icon="📘",
    layout="centered",
)


@st.cache_data(show_spinner=False)
def load_dictionary():
    """
    CSV 파일에서 단어 사전을 불러옵니다.
    1순위: 앱 폴더 안의 school_curriculum_2000words_clean.csv
    2순위: Google Drive 직접 다운로드 링크
    3순위: 예시 단어 사전
    """
    data_source = "예시 단어"

    try:
        if os.path.exists(CSV_FILE_NAME):
            df = pd.read_csv(CSV_FILE_NAME)
            data_source = f"로컬 CSV 파일: {CSV_FILE_NAME}"
        else:
            df = pd.read_csv(DOWNLOAD_URL)
            data_source = "Google Drive CSV 링크"

        required_columns = ["단어", "쉬운뜻"]
        missing_columns = [col for col in required_columns if col not in df.columns]
        if missing_columns:
            raise ValueError(f"CSV에 필요한 컬럼이 없습니다: {', '.join(missing_columns)}")

        dictionary = {}

        for _, row in df.iterrows():
            word = str(row.get("단어", "")).strip()
            meaning = str(row.get("쉬운뜻", "")).strip()

            if not word or word == "nan" or not meaning or meaning == "nan":
                continue

            examples = []
            for col in ["예문1", "예문2"]:
                if col in df.columns and pd.notna(row.get(col)):
                    example = str(row.get(col)).strip()
                    if example and example != "nan":
                        examples.append(example)

            dictionary[word] = {
                "설명": meaning,
                "예문": examples,
            }

        if not dictionary:
            raise ValueError("CSV에서 불러온 단어가 없습니다.")

        return dictionary, data_source

    except Exception:
        return SAMPLE_DICTIONARY, data_source


def search_word(dictionary, query):
    """입력 단어와 완전히 일치하는 항목을 먼저 찾고, 없으면 포함 검색 결과를 반환합니다."""
    query = query.strip()

    if query in dictionary:
        return "exact", [(query, dictionary[query])]

    partial_results = [
        (word, info)
        for word, info in dictionary.items()
        if query in word or word in query
    ]

    return "partial", partial_results[:10]


def show_word_card(word, info):
    """단어 설명 카드 출력"""
    st.subheader(f"⭐ {word}")
    st.markdown(f"**뜻:** {info['설명']}")

    examples = info.get("예문", [])
    if examples:
        st.markdown("**일상생활 예문**")
        for i, example in enumerate(examples[:2], start=1):
            st.write(f"{i}. {example}")
    else:
        st.info("예문은 아직 등록되어 있지 않아요.")


dictionary, data_source = load_dictionary()

st.title("📘 초등 눈높이 사전")
st.caption("단어를 입력하면 초등학생이 이해하기 쉬운 뜻과 예문을 보여주는 웹앱입니다.")

with st.expander("앱 사용 방법 보기"):
    st.markdown(
        """
        1. 아래 입력창에 알고 싶은 단어를 입력합니다.
        2. **단어 설명 보기** 버튼을 누릅니다.
        3. CSV 파일에 등록된 쉬운 뜻과 예문을 확인합니다.

        CSV 파일은 `단어`, `쉬운뜻`, `예문1`, `예문2` 컬럼으로 구성되어 있어야 합니다.
        """
    )

st.info(f"현재 불러온 단어 수: **{len(dictionary):,}개** / 데이터 출처: **{data_source}**")

word_input = st.text_input(
    "설명을 원하는 단어를 입력하세요.",
    placeholder="예: 사랑, 행성, 용기",
)

clicked = st.button("🔍 단어 설명 보기", type="primary")

if clicked:
    word = word_input.strip()

    if not word:
        st.warning("⚠️ 단어를 입력해 주세요!")
    else:
        result_type, results = search_word(dictionary, word)

        if result_type == "exact":
            show_word_card(results[0][0], results[0][1])

        elif results:
            st.warning(f"'{word}'와 완전히 같은 단어는 없지만, 비슷한 단어를 찾았어요.")
            for result_word, info in results:
                with st.container(border=True):
                    show_word_card(result_word, info)

        else:
            st.error(f"아직 '{word}' 단어에 대한 쉬운 설명이 등록되어 있지 않아요.")
            st.write("CSV 파일에 해당 단어를 추가하면 앱에서 바로 검색할 수 있어요.")

st.divider()

with st.expander("CSV 파일 형식 예시"):
    sample_df = pd.DataFrame(
        {
            "단어": ["사랑", "행성"],
            "쉬운뜻": [
                "누군가를 아끼고 좋아하는 따뜻한 마음이에요.",
                "태양 주위를 도는 큰 공 모양의 천체예요.",
            ],
            "예문1": [
                "엄마는 나를 사랑해 주세요.",
                "지구는 우리가 사는 행성이에요.",
            ],
            "예문2": [
                "친구를 사랑하는 마음으로 도와주었어요.",
                "과학 시간에 행성을 배웠어요.",
            ],
        }
    )
    st.dataframe(sample_df, use_container_width=True)

st.caption("Made with Streamlit")
