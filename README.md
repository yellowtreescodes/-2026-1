# 📜 한국사 타임라인 & 옵시디언 지식 그래프 검색엔진 (Korean History Timeline & Knowledge Graph Engine)

> **역사적 흐름(타임라인)과 사건·인물 간의 관계망(지식 그래프)을 50:50 분할 화면과 실시간 상호작용으로 입체적으로 탐색하는 차세대 한국사 교육/연구 웹 애플리케이션입니다.**

---

## ✨ 주요 기능 (Key Features)

### 🌗 1. 좌측 50:50 반반 그래프 모드 (Split-Half Interactive Drawer)
* **화면 분할 비교 분석**: 상단 컨트롤 바의 **`[🌗 좌측 반반 그래프 열기]`** 버튼을 누르면 화면이 정확히 **50:50(왼쪽 50vw 그래프 / 오른쪽 50vw 타임라인)**으로 분할됩니다.
* **양방향 실시간 동기화 포커스**:
  - **타임라인 → 그래프**: 타임라인 위의 흰색 캡슐 뱃지(예: `[조선 건국]`, `[안중근]`)를 클릭하면 좌측 반반 패널이 자동으로 열리며, 그래프 상의 해당 노드로 카메라가 즉시 줌인되고 맥락이 하이라이트됩니다.
  - **그래프 → 타임라인**: 좌측 지식 그래프나 하단 검색창에서 노드를 선택하면, 오른쪽 타임라인 트랙이 부드럽게 가로 스크롤(`scrollIntoView`)되며 해당 시대 블록/사건 표식에 골드 네온 하이라이트(`box-shadow`)가 점멸합니다.
* **상세 사료 뷰어 연동**: 노드 더블클릭 시 하단에 상세 정보창(`[상세보기 패널]`)이 열려 요약 및 위키링크(`[[연관 사건]]`)를 즉시 열람할 수 있습니다.

### 🌙 2. 다크모드 / 라이트모드 스위치 (Dark & Light Theme Switch)
* **원클릭 테마 전환**: 눈의 피로를 줄이고 직관적인 시각성을 높이는 **`[🌙 다크모드 / ☀️ 라이트모드]`** 스위치를 제공합니다.
* **스마트 로컬 스토리지 기억**: 브라우저를 닫았다 다시 열어도 사용자가 설정한 테마(`localStorage.getItem('theme_mode')`)를 기억하여 자동으로 적용합니다.
* **맞춤형 컬러링**: 다크모드 활성화 시 배경(`#121216`), 컨트롤 바, 시대 파스텔 블록, 연도 및 세기 텍스트(`골드 앰버 #ffd166`), 캡슐 뱃지가 다크 테마 전용 스타일로 고급스럽게 변환됩니다.

### 🔍 3. 초고속 검색 & 실시간 자동완성엔진 (Search & Autocomplete Engine)
* **실시간 자동완성 키보드 내비게이션**: 검색창(`#split-search-input`) 입력 시 일치하는 사건/인물이 드롭다운으로 표시되며, 화살표(`↑/↓`)와 엔터(`Enter`) 키로 즉시 포커싱할 수 있습니다.
* **스마트 태그 및 필터링**: 태그 필터 체크박스(문서, 정치, 문화 등) 및 노드 텍스트 검색(`scrollAndHighlightTimeline`)을 지원합니다.

### 🎨 4. 옵시디언 파스텔 컬러링 & 범용 해싱 (Obsidian Pastel Palette)
* **자동 키워드 우선순위 매칭**:
  - **인물(Person)** (`안중근`, `고종`, `이성계`, `이순신` 등): **민트 틸 그린** (`#689D8A`)
  - **시대/왕조(Era/Empire)** (`대한제국`, `건국`, `개항기` 등): **로즈 핑크 / 골드** (`#D4A373`)
  - **사건/전쟁(Event/War)** (`임진왜란`, `독립운동`, `조약` 등): **코랄 핑크** (`#D17B68`)
  - **제도/사료(System/Doc)** (`환구단`, `양전사업`, `개혁` 등): **스카이 블루** (`#5C80BC`)
  - **문화/종교(Culture)** (`유산`, `교육` 등): **라벤더** (`#6D6380`)
* **Universal Hashing**: 미분류 신규 데이터입력 시에도 문자열 기반 해싱으로 고유한 파스텔 색상이 영구적으로 일관되게 부여됩니다.

### 📜 5. 마우스 휠 변환 가로 스크롤 & 동적 너비 최적화
* **세로 휠 → 가로 스크롤 자동 변환**: 일반 마우스 세로 휠(`wheel` event)을 굴려도 거대한 역사 타임라인을 부드럽게 좌우로 탐색할 수 있습니다.
* **너비 동적 계산 및 클리핑 방지**: 사건 수에 비례한 시대 블록 너비 자동 계산(`app.py`)과 `overflow: visible` 처리를 통해 스크롤 중 사건 표식이 잘리거나 사라지지 않습니다.

---

## 🛠 기술 스택 (Technology Stack)

* **Backend**: Python 3.x, Flask (`app.py`)
* **Frontend**: HTML5, Vanilla CSS (`static/style.css`), Vanilla JavaScript
* **Graph Engine**: Vis.js Network 2D Physics Engine (`https://unpkg.com/vis-network`)
* **Data Storage**: JSON (`data/events.json`) with Obsidian `[[Wiki-Link]]` Syntax

---

## 🚀 설치 및 실행 방법 (Quick Start)

### 1. 저장소 클론 (Clone Repository)
```bash
git clone https://github.com/yellowtreescodes/-2026-1.git
cd gochonhs-beta
```

### 2. 의존성 설치 (Install Dependencies)
Python 환경에서 Flask를 설치합니다.
```bash
pip install flask
```

### 3. 서버 실행 (Run Server)
```bash
python app.py
```
* 서버가 시작되면 터미널에 `* Running on http://127.0.0.1:5000` 안내가 표시됩니다.

### 4. 웹 브라우저 접속 (Access Web App)
* **메인 타임라인 & 좌측 반반 모드**: [http://localhost:5000](http://localhost:5000)
* **지식 그래프 전체화면 뷰어**: [http://localhost:5000/graph](http://localhost:5000/graph)

---

## 📂 프로젝트 파일 구조 (Project Structure)

```text
gochonhs-beta/
├── app.py                     # Flask 백엔드 서버 및 시대(ERAS) 동적 너비 계산 엔진
├── data/
│   └── events.json            # 한국사 사건/인물/사료 단위자료 DB (옵시디언 [[위키링크]] 지원)
├── static/
│   ├── style.css              # 타임라인 트랙, 흰색 캡슐 뱃지, 다크모드/라이트모드 전용 스타일시트
│   └── images/                # 인물/사건 참조 이미지 (예: ahn_jung_geun.jpg)
├── templates/
│   ├── index.html             # 메인 타임라인 페이지 & 좌측 50vw 반반 모드 상호작용 서랍 패널
│   └── graph.html             # 전체화면 지식 그래프 검색엔진 뷰어
├── tests/
│   └── test_timeline_events.py # 단위 검증 테스트
└── README.md                  # 프로젝트 설명서
```

---

## 📝 데이터 추가 방법 (How to Add Events)

`data/events.json` 파일에 아래와 같이 객체를 추가하면 타임라인과 지식 그래프에 실시간으로 자동 연동됩니다:

```json
{
  "id": 17,
  "era_category": "empire",
  "era_name": "개항기 및 대한제국",
  "year": "1909년",
  "title": "안중근",
  "thumbnail_icon": "🎯",
  "tags": ["대한제국", "독립운동", "인물"],
  "summary": "하얼빈에서 이토 히로부미를 사살한 독립운동가.",
  "detail_content": "1909년 하얼빈에서 이토 히로부미를 사살한 인물. [[대한제국]] 국권을 지키기 위한 투쟁의 상징."
}
```
* **`[[대상 제목]]` 구문**: `detail_content`나 `summary` 내에 `[[대한제국]]`과 같이 대괄호 2개를 감싸면 그래프 노드 간 연결선(Edge)이 자동으로 생성됩니다.