# 📘 초등 눈높이 사전

초등학생이 교과 어휘를 쉽게 이해할 수 있도록 **단어의 쉬운 뜻과 일상생활 예문**을 보여주는 Streamlit 웹앱입니다.

Colab에서 만든 `ipywidgets` 기반 단어 설명 코드를 웹앱 배포용으로 바꾼 버전입니다.

---

## 주요 기능

| 기능 | 설명 |
|------|------|
| 단어 검색 | 입력한 단어를 CSV 사전에서 검색 |
| 쉬운 뜻 출력 | 초등학생 눈높이에 맞는 뜻 설명 제공 |
| 예문 출력 | 일상생활에서 쓸 수 있는 예문 2개 제공 |
| 부분 검색 | 정확히 일치하는 단어가 없으면 비슷한 단어 제시 |
| 예시 사전 | CSV를 불러오지 못해도 예시 단어로 실행 가능 |

---

## 파일 구조

```bash
word-explainer-app/
├── app.py                              # Streamlit 메인 앱
├── requirements.txt                    # 필요한 패키지 목록
├── README.md                           # 사용 설명서
└── school_curriculum_2000words_clean.csv  # 선택: 단어 사전 CSV 파일
```

---

## CSV 파일 형식

앱에서 사용하는 CSV 파일은 아래 컬럼명을 가져야 합니다.

| 컬럼명 | 설명 |
|--------|------|
| 단어 | 검색할 단어 |
| 쉬운뜻 | 초등학생 수준의 쉬운 뜻 |
| 예문1 | 첫 번째 예문 |
| 예문2 | 두 번째 예문 |

예시:

```csv
단어,쉬운뜻,예문1,예문2
사랑,누군가를 아끼고 좋아하는 따뜻한 마음이에요.,엄마는 나를 사랑해 주세요.,친구를 사랑하는 마음으로 도와주었어요.
행성,태양 주위를 도는 큰 공 모양의 천체예요.,지구는 우리가 사는 행성이에요.,과학 시간에 행성을 배웠어요.
```

---

## 로컬 실행 방법

터미널에서 아래 명령어를 실행합니다.

```bash
pip install -r requirements.txt
streamlit run app.py
```

브라우저에서 아래 주소로 접속합니다.

```bash
http://localhost:8501
```

---

## Streamlit Community Cloud 무료 배포 방법

1. 이 폴더를 GitHub 저장소에 올립니다.

```bash
git init
git add .
git commit -m "초등 눈높이 사전 앱 만들기"
git branch -M main
git remote add origin https://github.com/사용자명/저장소명.git
git push -u origin main
```

2. [Streamlit Community Cloud](https://share.streamlit.io)에 접속합니다.

3. GitHub 계정으로 로그인합니다.

4. **New app**을 누릅니다.

5. 저장소, 브랜치, `app.py`를 선택합니다.

6. **Deploy**를 누르면 웹앱 링크가 생성됩니다.

---

## 주의할 점

- CSV 파일을 GitHub 저장소에 함께 올리면 가장 안정적으로 실행됩니다.
- CSV 파일을 올리지 않아도 `app.py` 안의 Google Drive 직접 다운로드 링크를 통해 불러오도록 되어 있습니다.
- Google Drive 링크가 비공개이면 Streamlit에서 CSV를 불러오지 못할 수 있습니다.
- 이 경우 Google Drive 파일 공유 설정을 **링크가 있는 모든 사용자 보기 가능**으로 바꾸거나, CSV 파일을 GitHub 저장소에 직접 넣는 것이 좋습니다.

---

## 과제 제출 시 설명 예시

이 웹앱은 Colab에서 작성한 초등 눈높이 단어 설명 코드를 Streamlit 웹앱으로 변환한 것입니다.  
사용자가 단어를 입력하면 CSV 파일에 저장된 `단어`, `쉬운뜻`, `예문1`, `예문2` 정보를 검색하여 초등학생이 이해하기 쉬운 뜻과 예문을 보여줍니다.  
이를 통해 교과 어휘 학습이나 어휘 지도 활동에서 간단히 활용할 수 있습니다.
