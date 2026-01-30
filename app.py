# 필요한 라이브러리들
import streamlit as st
import google.generativeai as genai
from PyPDF2 import PdfReader
import os
from dotenv import load_dotenv
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# 환경 변수 로드
load_dotenv()

# Gemini API 키 설정
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=GOOGLE_API_KEY)

# 웹 페이지 설정
st.set_page_config(
    page_title="DocuMind AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 커스텀 CSS - 모던하고 세련된 디자인
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* 전체 배경 */
    .stApp {
        background: linear-gradient(135deg, #0f0f23 0%, #1a1a2e 50%, #16213e 100%);
        font-family: 'Inter', sans-serif;
    }
    
    /* 메인 컨텐츠 영역 */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1200px;
    }
    
    /* 헤더 스타일 */
    h1 {
        font-family: 'Space Mono', monospace;
        font-weight: 700;
        font-size: 3.5rem !important;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.5rem !important;
        letter-spacing: -0.02em;
        animation: fadeInDown 0.8s ease-out;
    }
    
    h2 {
        color: #e0e0e0;
        font-weight: 600;
        font-size: 1.8rem !important;
        margin-top: 2rem !important;
        margin-bottom: 1rem !important;
    }
    
    h3 {
        color: #b0b0b0;
        font-weight: 500;
        font-size: 1.3rem !important;
    }
    
    /* 서브헤더 */
    .subtitle {
        color: #9ca3af;
        font-size: 1.2rem;
        font-weight: 300;
        margin-bottom: 3rem;
        animation: fadeIn 1s ease-out 0.3s both;
    }
    
    /* 사이드바 */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1e1e3f 0%, #2a2a4a 100%);
        border-right: 1px solid rgba(139, 92, 246, 0.1);
    }
    
    [data-testid="stSidebar"] h1, 
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: #e0e0e0;
    }
    
    /* 텍스트 인풋 */
    .stTextInput > div > div > input {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(139, 92, 246, 0.3);
        border-radius: 12px;
        color: #e0e0e0;
        font-size: 1rem;
        padding: 1rem 1.25rem;
        transition: all 0.3s ease;
        backdrop-filter: blur(10px);
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #8b5cf6;
        box-shadow: 0 0 0 3px rgba(139, 92, 246, 0.1);
        background: rgba(255, 255, 255, 0.08);
    }
    
    /* 버튼 스타일 */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
        width: 100%;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
    }
    
    .stButton > button:active {
        transform: translateY(0);
    }
    
    /* 파일 업로더 */
    [data-testid="stFileUploader"] {
        background: rgba(255, 255, 255, 0.03);
        border: 2px dashed rgba(139, 92, 246, 0.3);
        border-radius: 16px;
        padding: 2rem;
        transition: all 0.3s ease;
    }
    
    [data-testid="stFileUploader"]:hover {
        border-color: rgba(139, 92, 246, 0.6);
        background: rgba(255, 255, 255, 0.05);
    }
    
    /* Info/Success/Warning 박스 */
    .stInfo, .stSuccess, .stWarning {
        background: rgba(255, 255, 255, 0.05);
        border-left: 4px solid #8b5cf6;
        border-radius: 8px;
        padding: 1rem 1.5rem;
        backdrop-filter: blur(10px);
        animation: slideInLeft 0.5s ease-out;
    }
    
    .stSuccess {
        border-left-color: #10b981;
    }
    
    .stWarning {
        border-left-color: #f59e0b;
    }
    
    /* 답변 영역 */
    .answer-box {
        background: linear-gradient(135deg, rgba(139, 92, 246, 0.1) 0%, rgba(102, 126, 234, 0.1) 100%);
        border: 1px solid rgba(139, 92, 246, 0.2);
        border-radius: 16px;
        padding: 2rem;
        margin: 2rem 0;
        backdrop-filter: blur(20px);
        box-shadow: 0 8px 32px rgba(139, 92, 246, 0.15);
        animation: fadeInUp 0.6s ease-out;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background: rgba(255, 255, 255, 0.03);
        border-radius: 12px;
        border: 1px solid rgba(139, 92, 246, 0.2);
        color: #e0e0e0;
        font-weight: 500;
        transition: all 0.3s ease;
    }
    
    .streamlit-expanderHeader:hover {
        background: rgba(255, 255, 255, 0.05);
        border-color: rgba(139, 92, 246, 0.4);
    }
    
    /* 스피너 */
    .stSpinner > div {
        border-color: #8b5cf6 transparent transparent transparent;
    }
    
    /* 일반 텍스트 */
    p, li, span, div {
        color: #d1d5db;
    }
    
    /* 코드 블록 */
    code {
        background: rgba(139, 92, 246, 0.1);
        color: #c084fc;
        padding: 0.2rem 0.4rem;
        border-radius: 4px;
        font-family: 'Space Mono', monospace;
    }
    
    /* 애니메이션 */
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes slideInLeft {
        from {
            opacity: 0;
            transform: translateX(-20px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    
    /* 스크롤바 */
    ::-webkit-scrollbar {
        width: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(255, 255, 255, 0.05);
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
        border-radius: 5px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(180deg, #764ba2 0%, #667eea 100%);
    }
    
    /* 뱃지 스타일 */
    .badge {
        display: inline-block;
        background: linear-gradient(135deg, rgba(139, 92, 246, 0.2) 0%, rgba(102, 126, 234, 0.2) 100%);
        border: 1px solid rgba(139, 92, 246, 0.3);
        color: #c084fc;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        margin: 0.25rem;
    }
    
    /* 카드 스타일 */
    .info-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(139, 92, 246, 0.2);
        border-radius: 16px;
        padding: 1.5rem;
        margin: 1rem 0;
        backdrop-filter: blur(10px);
        transition: all 0.3s ease;
    }
    
    .info-card:hover {
        background: rgba(255, 255, 255, 0.05);
        border-color: rgba(139, 92, 246, 0.4);
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(139, 92, 246, 0.15);
    }
</style>
""", unsafe_allow_html=True)

# 헤더
st.markdown("<h1>🧠 DocuMind AI</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Transform your documents into intelligent conversations</p>", unsafe_allow_html=True)

# PDF 텍스트 추출 (메모리 안전)
def extract_text_from_pdf(pdf_file):
    """
    PDF에서 텍스트를 안전하게 추출합니다.
    큰 PDF도 처리할 수 있도록 페이지 제한을 둡니다.
    """
    try:
        pdf_reader = PdfReader(pdf_file)
        text = ""
        max_pages = min(100, len(pdf_reader.pages))  # 최대 100페이지
        
        for i, page in enumerate(pdf_reader.pages[:max_pages]):
            try:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
            except Exception as e:
                st.warning(f"⚠️ Could not extract page {i+1}")
                continue
        
        return text
    except Exception as e:
        st.error(f"❌ Error reading PDF: {str(e)}")
        return ""

# 텍스트 분할 (메모리 효율적)
def split_text_into_chunks(text, chunk_size=1000, overlap=200):
    """
    메모리 효율적으로 텍스트를 분할합니다.
    큰 문서도 안전하게 처리할 수 있습니다.
    """
    # 텍스트가 너무 크면 먼저 줄 단위로 나누기
    if len(text) > 1000000:  # 1MB 이상
        # 줄바꿈으로 먼저 분할
        lines = text.split('\n')
        text = '\n'.join(lines[:10000])  # 처음 10000줄만 처리
    
    chunks = []
    start = 0
    text_length = len(text)
    
    # 안전장치: 최대 chunk 개수 제한
    max_chunks = 500
    
    while start < text_length and len(chunks) < max_chunks:
        end = min(start + chunk_size, text_length)
        
        # 문장 끝에서 자르기 시도
        if end < text_length:
            # 마지막 마침표나 줄바꿈 찾기
            for i in range(end, max(start, end - 100), -1):
                if text[i] in '.!?\n':
                    end = i + 1
                    break
        
        chunk = text[start:end].strip()
        
        if chunk and len(chunk) > 50:  # 너무 짧은 조각 제외
            chunks.append(chunk)
        
        # 다음 시작점
        start = end - overlap
        
        # 무한 루프 방지
        if start >= end - 10:
            start = end
    
    return chunks

# 벡터 저장소
class SimpleVectorStore:
    def __init__(self, text_chunks):
        self.chunks = text_chunks
        self.vectorizer = TfidfVectorizer(max_features=1000)
        self.vectors = self.vectorizer.fit_transform(text_chunks)
    
    def search(self, query, k=3):
        query_vector = self.vectorizer.transform([query])
        similarities = cosine_similarity(query_vector, self.vectors)[0]
        top_indices = np.argsort(similarities)[::-1][:k]
        
        results = []
        for idx in top_indices:
            results.append({
                'content': self.chunks[idx],
                'score': float(similarities[idx])
            })
        
        return results

# 답변 생성
def answer_question(vector_store, question):
    results = vector_store.search(question, k=3)
    context = "\n\n".join([result['content'] for result in results])
    
    model_names = [
        'gemini-2.5-flash',
        'models/gemini-2.5-flash',
        'gemini-2.0-flash-exp',
        'models/gemini-2.0-flash-exp',
        'gemini-1.5-flash',
        'models/gemini-1.5-flash',
    ]
    
    model = None
    for model_name in model_names:
        try:
            model = genai.GenerativeModel(
                model_name,
                generation_config={
                    'temperature': 0.3,
                    'max_output_tokens': 2048,
                }
            )
            test = model.generate_content("hi")
            st.session_state.current_model = model_name
            break
        except:
            continue
    
    if model is None:
        model = genai.GenerativeModel(
            'gemini-1.5-flash',
            generation_config={
                'temperature': 0.3,
                'max_output_tokens': 2048,
            }
        )
        st.session_state.current_model = 'gemini-1.5-flash'
    
    prompt = f"""다음 문서 내용을 바탕으로 질문에 답변해주세요.
문서에 없는 내용은 "문서에서 해당 정보를 찾을 수 없습니다"라고 답변하세요.

문서 내용:
{context}

질문: {question}

답변:"""
    
    try:
        response = model.generate_content(prompt)
        answer = response.text
    except Exception as e:
        answer = f"답변 생성 중 오류가 발생했습니다: {str(e)}"
    
    return {
        'answer': answer,
        'source_docs': results
    }

# 세션 상태 초기화
if 'vector_store' not in st.session_state:
    st.session_state.vector_store = None
if 'current_model' not in st.session_state:
    st.session_state.current_model = None
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

# 사이드바
with st.sidebar:
    st.markdown("### 📁 Document Upload")
    
    uploaded_files = st.file_uploader(
        "Upload PDF or TXT files",
        type=['pdf', 'txt'],
        accept_multiple_files=True,
        help="Upload one or multiple documents to analyze"
    )
    
    if st.button("🚀 Process Documents", use_container_width=True):
        if uploaded_files:
            with st.spinner("Processing your documents..."):
                all_text = ""
                file_count = 0
                
                for uploaded_file in uploaded_files:
                    try:
                        if uploaded_file.type == "application/pdf":
                            text = extract_text_from_pdf(uploaded_file)
                        else:
                            # 텍스트 파일 크기 체크
                            content = uploaded_file.read()
                            if len(content) > 5000000:  # 5MB 제한
                                st.warning(f"⚠️ {uploaded_file.name} is too large (>5MB). Skipping...")
                                continue
                            text = content.decode('utf-8', errors='ignore')
                        
                        # 각 파일당 최대 500KB로 제한
                        if len(text) > 500000:
                            text = text[:500000]
                            st.info(f"ℹ️ {uploaded_file.name} was truncated to 500KB")
                        
                        all_text += text + "\n\n"
                        file_count += 1
                        
                    except Exception as e:
                        st.error(f"❌ Error processing {uploaded_file.name}: {str(e)}")
                        continue
                
                if all_text.strip():
                    try:
                        chunks = split_text_into_chunks(all_text)
                        
                        if len(chunks) == 0:
                            st.error("❌ No valid text chunks created")
                        else:
                            st.session_state.vector_store = SimpleVectorStore(chunks)
                            st.success(f"✅ Processed {file_count} files into {len(chunks)} chunks!")
                    except MemoryError:
                        st.error("❌ Memory error! Try uploading smaller files or fewer files at once.")
                    except Exception as e:
                        st.error(f"❌ Error creating vector store: {str(e)}")
                else:
                    st.warning("⚠️ No text content found in uploaded files")
        else:
            st.warning("⚠️ Please upload files first")
    
    st.markdown("---")
    
    # 모델 정보
    if st.session_state.current_model:
        st.markdown(f"""
        <div class='info-card'>
            <strong>🤖 Active Model</strong><br>
            <span class='badge'>{st.session_state.current_model}</span>
        </div>
        """, unsafe_allow_html=True)
    
    # 통계
    if st.session_state.vector_store:
        st.markdown(f"""
        <div class='info-card'>
            <strong>📊 Statistics</strong><br>
            Documents: <span class='badge'>{len(st.session_state.vector_store.chunks)}</span><br>
            Questions: <span class='badge'>{len(st.session_state.chat_history)}</span>
        </div>
        """, unsafe_allow_html=True)

# 메인 영역
col1, col2 = st.columns([2, 1])

with col1:
    if st.session_state.vector_store is not None:
        st.markdown("### 💬 Ask Anything")
        
        question = st.text_input(
            "Your question",
            placeholder="What would you like to know about your documents?",
            label_visibility="collapsed"
        )
        
        if st.button("✨ Get Answer", use_container_width=True) and question:
            with st.spinner("Generating answer..."):
                result = answer_question(st.session_state.vector_store, question)
                st.session_state.chat_history.append({
                    'question': question,
                    'answer': result['answer']
                })
                
                st.markdown(f"""
                <div class='answer-box'>
                    <h3 style='margin-top: 0; color: #c084fc;'>💡 Answer</h3>
                    <p style='font-size: 1.1rem; line-height: 1.8;'>{result['answer']}</p>
                </div>
                """, unsafe_allow_html=True)
                
                with st.expander("📚 View Source Documents"):
                    for i, doc in enumerate(result['source_docs']):
                        st.markdown(f"""
                        <div class='info-card'>
                            <strong>Source {i+1}</strong> 
                            <span class='badge'>Relevance: {doc['score']:.2%}</span>
                            <p style='margin-top: 0.5rem; font-size: 0.9rem;'>{doc['content'][:300]}...</p>
                        </div>
                        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class='info-card' style='text-align: center; padding: 3rem;'>
            <h3>👋 Welcome to DocuMind AI</h3>
            <p>Upload your documents using the sidebar to get started</p>
            <br>
            <div style='display: flex; gap: 1rem; justify-content: center; flex-wrap: wrap;'>
                <span class='badge'>📄 PDF Support</span>
                <span class='badge'>📝 Text Files</span>
                <span class='badge'>🤖 AI Powered</span>
                <span class='badge'>⚡ Fast Search</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

with col2:
    st.markdown("### ℹ️ How It Works")
    
    st.markdown("""
    <div class='info-card'>
        <strong>1️⃣ Upload</strong>
        <p style='font-size: 0.9rem; margin-top: 0.5rem;'>Add your PDF or text documents</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class='info-card'>
        <strong>2️⃣ Process</strong>
        <p style='font-size: 0.9rem; margin-top: 0.5rem;'>AI analyzes and indexes content</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class='info-card'>
        <strong>3️⃣ Ask</strong>
        <p style='font-size: 0.9rem; margin-top: 0.5rem;'>Get instant, accurate answers</p>
    </div>
    """, unsafe_allow_html=True)

# 대화 기록
if st.session_state.chat_history:
    st.markdown("---")
    st.markdown("### 📜 Conversation History")
    
    for i, chat in enumerate(reversed(st.session_state.chat_history[-5:])):
        with st.expander(f"Q: {chat['question'][:50]}...", expanded=False):
            st.markdown(f"**Question:** {chat['question']}")
            st.markdown(f"**Answer:** {chat['answer']}")