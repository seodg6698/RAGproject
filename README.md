"# RAGproject" 
# 🧠 DocuMind AI

<div align="center">

![DocuMind AI](https://img.shields.io/badge/DocuMind-AI%20Powered-purple?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.11+-blue?style=for-the-badge&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.31+-red?style=for-the-badge&logo=streamlit)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

**Transform your documents into intelligent conversations**

현대적이고 세련된 UI를 갖춘 RAG(Retrieval-Augmented Generation) 기반 문서 Q&A 챗봇

[기능](#-주요-기능) • [설치](#-설치-방법) • [사용법](#-사용-방법) • [기술 스택](#-기술-스택)

</div>

---

## 📋 목차

- [소개](#-소개)
- [주요 기능](#-주요-기능)
- [기술 스택](#-기술-스택)
- [설치 방법](#-설치-방법)
- [사용 방법](#-사용-방법)
- [프로젝트 구조](#-프로젝트-구조)
- [작동 원리](#-작동-원리)
- [제한사항](#-제한사항)
- [문제 해결](#-문제-해결)
- [기여하기](#-기여하기)
- [라이선스](#-라이선스)

---

## 🎯 소개

**DocuMind AI**는 개인 문서를 기반으로 질문에 답변하는 AI 챗봇입니다. RAG(Retrieval-Augmented Generation) 기술을 활용하여 업로드한 문서의 내용을 정확하게 참조하면서 답변을 생성합니다.

### 왜 DocuMind AI인가?

- ✅ **정확성**: 문서 내용을 직접 참조하여 환각(hallucination) 방지
- ✅ **편리성**: 드래그 앤 드롭으로 간편한 문서 업로드
- ✅ **효율성**: TF-IDF 기반 빠른 검색
- ✅ **무료**: Google Gemini API 무료 티어 사용
- ✅ **세련된 UI**: 다크 모드 기반 모던한 디자인

---

## ✨ 주요 기능

### 📄 문서 처리
- **PDF 지원**: 최대 100페이지 자동 처리
- **TXT 지원**: 최대 5MB 텍스트 파일
- **다중 파일**: 여러 문서 동시 업로드
- **스마트 분할**: 문맥을 유지하면서 효율적으로 분할

### 🤖 AI 답변
- **Gemini 2.5 Flash**: 최신 Google AI 모델 (자동 fallback)
- **문서 기반 답변**: 업로드한 문서만을 참조
- **소스 표시**: 답변 근거가 된 문서 부분 확인 가능
- **대화 기록**: 최근 질문 기록 저장

### 🎨 사용자 경험
- **다크 모드**: 눈이 편한 다크 테마
- **그라데이션 디자인**: 보라색 네온 강조
- **애니메이션**: 부드러운 페이드인/슬라이드 효과
- **반응형**: 다양한 화면 크기 지원
- **실시간 통계**: 문서 수, 질문 수 표시

---

## 🛠 기술 스택

### Core Technologies
- **Python 3.11+**: 프로그래밍 언어
- **Streamlit**: 웹 인터페이스 프레임워크
- **Google Gemini API**: AI 답변 생성

### NLP & ML
- **scikit-learn**: TF-IDF 벡터화 및 코사인 유사도
- **NumPy**: 수치 연산

### Document Processing
- **PyPDF2**: PDF 텍스트 추출

### Design
- **Custom CSS**: 모던한 UI/UX
- **Google Fonts**: Space Mono + Inter

---

## 📦 설치 방법

### 1. 저장소 클론

```bash
git clone https://github.com/yourusername/documind-ai.git
cd documind-ai
```

### 2. Python 환경 설정

```bash
# Python 3.11 이상 확인
python --version

# 가상환경 생성 (선택사항)
python -m venv venv

# 가상환경 활성화
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

### 3. 필요한 패키지 설치

```bash
pip install streamlit python-dotenv google-generativeai pypdf2 scikit-learn numpy
```

또는 requirements.txt 사용:

```bash
pip install -r requirements.txt
```

### 4. API 키 설정

1. [Google AI Studio](https://makersuite.google.com/app/apikey)에서 API 키 발급
2. 프로젝트 루트에 `.env` 파일 생성:

```bash
GOOGLE_API_KEY=your_api_key_here
```

⚠️ **보안 주의**: `.env` 파일을 Git에 커밋하지 마세요!

---

## 🚀 사용 방법

### 1. 애플리케이션 실행

```bash
streamlit run documind_ai.py
```

브라우저가 자동으로 열립니다. (기본: `http://localhost:8501`)

### 2. 문서 업로드

1. 왼쪽 사이드바의 **"Document Upload"** 섹션으로 이동
2. **"Browse files"** 또는 드래그 앤 드롭으로 파일 업로드
3. **"🚀 Process Documents"** 버튼 클릭

### 3. 질문하기

1. 메인 화면의 텍스트 입력창에 질문 입력
2. **"✨ Get Answer"** 버튼 클릭
3. AI가 문서를 참조하여 답변 생성

### 4. 소스 확인

- **"📚 View Source Documents"** 확장하여 답변 근거 확인
- 각 소스의 관련도(Relevance) 점수 표시

---

## 📁 프로젝트 구조

```
documind-ai/
├── documind_ai.py          # 메인 애플리케이션
├── .env                    # API 키 (Git 제외)
├── .gitignore             # Git 무시 파일 목록
├── requirements.txt       # Python 패키지 목록
├── README.md             # 프로젝트 문서
└── screenshots/          # 스크린샷 (선택)
    ├── main.png
    └── answer.png
```

---

## 🔍 작동 원리

### RAG (Retrieval-Augmented Generation) 프로세스

```
📄 문서 업로드
    ↓
📝 텍스트 추출 (PDF/TXT)
    ↓
✂️ 텍스트 분할 (1000자 chunks, 200자 overlap)
    ↓
🔢 TF-IDF 벡터화
    ↓
💾 벡터 저장소에 저장
    ↓
❓ 사용자 질문
    ↓
🔍 유사도 검색 (코사인 유사도)
    ↓
📋 상위 3개 관련 문서 추출
    ↓
🤖 Gemini AI에 문서 + 질문 전달
    ↓
💬 답변 생성
```

### 핵심 알고리즘

**1. TF-IDF (Term Frequency-Inverse Document Frequency)**
- 각 단어의 중요도를 수치화
- 문서에서 자주 나오지만 전체적으로는 희귀한 단어에 높은 점수

**2. 코사인 유사도**
- 질문 벡터와 문서 벡터의 각도로 유사도 측정
- 1에 가까울수록 유사, 0에 가까울수록 다름

**3. 스마트 분할**
- 문장 끝(.!?\n)에서 자르기
- 문맥 유지를 위한 overlap
- 너무 짧은 조각 필터링

---

## ⚠️ 제한사항

### 파일 크기
- **PDF**: 최대 100페이지
- **TXT**: 최대 5MB
- **각 파일**: 500KB 초과 시 자동 잘림

### 처리 용량
- **최대 Chunks**: 500개
- **대용량 문서**: 처음 10,000줄만 처리

### API 제한
- **Google Gemini**: 무료 티어 할당량 제한
- 1분당 요청 수 제한 있음

### 권장 사양
- 작은 문서 여러 개보다 **중간 크기 문서 소수** 권장
- PDF: 10-50페이지
- TXT: 1-2MB

---

## 🔧 문제 해결

### Q: "MemoryError" 발생
**A**: 파일이 너무 큽니다. 다음을 시도하세요:
- 문서를 작은 파일로 분할
- 한 번에 1-2개 파일만 업로드
- 불필요한 페이지 제거

### Q: "API 키 오류" 발생
**A**: API 키를 확인하세요:
```bash
# .env 파일 확인
cat .env

# API 키 테스트
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print(os.getenv('GOOGLE_API_KEY'))"
```

### Q: 모델을 찾을 수 없음 (NOT_FOUND)
**A**: 자동으로 사용 가능한 모델을 찾습니다. 다음 순서로 시도:
1. gemini-2.5-flash
2. gemini-2.0-flash-exp
3. gemini-1.5-flash (기본값)

### Q: 답변이 부정확함
**A**: 다음을 확인하세요:
- 문서에 관련 정보가 포함되어 있는지
- 질문이 명확한지
- 문서가 올바르게 처리되었는지 (통계 확인)

### Q: 느린 응답 속도
**A**: 다음을 시도하세요:
- 문서 크기 줄이기
- chunk 수 줄이기 (chunk_size 증가)
- 인터넷 연결 확인

---

## 🤝 기여하기

기여는 언제나 환영합니다! 다음 방법으로 기여할 수 있습니다:

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### 개선 아이디어
- [ ] 더 많은 파일 형식 지원 (DOCX, XLSX)
- [ ] 대화 기록 영구 저장
- [ ] 문서 요약 기능
- [ ] 다국어 지원
- [ ] 음성 입력/출력

---

## 📊 성능 벤치마크

| 문서 크기 | 처리 시간 | Chunks | 답변 시간 |
|-----------|-----------|--------|-----------|
| 10 페이지 PDF | ~2초 | ~15개 | ~3초 |
| 50 페이지 PDF | ~8초 | ~70개 | ~4초 |
| 2MB TXT | ~5초 | ~100개 | ~5초 |

*Intel i5, 16GB RAM 기준*

---

## 🙏 감사의 말

이 프로젝트는 다음 오픈소스 프로젝트들을 사용합니다:

- [Streamlit](https://streamlit.io/) - 웹 인터페이스
- [Google Generative AI](https://ai.google.dev/) - AI 모델
- [scikit-learn](https://scikit-learn.org/) - 머신러닝 도구
- [PyPDF2](https://pypdf2.readthedocs.io/) - PDF 처리

---

## 📝 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다. 자세한 내용은 `LICENSE` 파일을 참조하세요.

---

## 📧 연락처

프로젝트 링크: [https://github.com/yourusername/documind-ai](https://github.com/yourusername/documind-ai)

버그 리포트 & 기능 요청: [Issues](https://github.com/yourusername/documind-ai/issues)

---

<div align="center">

**Made with ❤️ and AI**

⭐ 이 프로젝트가 도움이 되셨다면 Star를 눌러주세요!

</div>