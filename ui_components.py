"""
UI komponentai ir stiliai
"""

CUSTOM_CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=Inter:wght@300;400;500;600;700&display=swap');
    
    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', sans-serif;
    }
    
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 50%, #334155 100%);
        min-height: 100vh;
        color: #f1f5f9;
    }
    
    /* Šoninė juosta */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1e3a5f 0%, #0f172a 100%);
        border-right: 1px solid rgba(148, 163, 184, 0.2);
    }
    
    [data-testid="stSidebar"] * {
        color: #f1f5f9 !important;
    }
    
    [data-testid="stSidebar"] h3 {
        color: #ffffff !important;
    }
    
    /* Pagrindinis turinys */
    .main .block-container {
        padding: 2rem 3rem;
        max-width: 1400px;
    }
    
    h1, h2, h3, h4, h5, h6 {
        font-family: 'Space Grotesk', sans-serif !important;
        color: #ffffff !important;
        font-weight: 700 !important;
        letter-spacing: -0.02em;
    }
    
    h1 {
        font-size: 2.5rem !important;
        margin-bottom: 0.5rem !important;
        background: linear-gradient(135deg, #60a5fa 0%, #a78bfa 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    h3 {
        font-size: 1.5rem !important;
        color: #f1f5f9 !important;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.75rem 2rem !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 12px rgba(59, 130, 246, 0.4) !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 20px rgba(59, 130, 246, 0.6) !important;
    }
    
    .stButton > button:disabled {
        background: linear-gradient(135deg, #475569 0%, #334155 100%) !important;
        box-shadow: none !important;
        cursor: not-allowed !important;
        opacity: 0.6 !important;
    }
    
    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%) !important;
        color: #ffffff !important;
        font-weight: 700 !important;
        font-size: 16px !important;
        text-transform: uppercase !important;
        border-radius: 12px !important;
        padding: 0.75rem 2rem !important;
        box-shadow: 0 4px 12px rgba(59, 130, 246, 0.4) !important;
    }
    
    .stButton > button[kind="primary"]:hover {
        background: linear-gradient(135deg, #2563eb 0%, #7c3aed 100%) !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 20px rgba(59, 130, 246, 0.6) !important;
    }
    
    /* Formos pateikimo mygtukas*/
    .stFormSubmitButton > button {
        background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%) !important;
        color: #ffffff !important;
        font-weight: 700 !important;
        font-size: 16px !important;
        text-transform: uppercase !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.75rem 2rem !important;
    }
    
    .stFormSubmitButton > button:hover {
        background: linear-gradient(135deg, #2563eb 0%, #7c3aed 100%) !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 20px rgba(59, 130, 246, 0.6) !important;
    }
    
    /* Įvesties laukai */
    .stTextArea textarea, .stTextInput input, .stSelectbox select {
        background: rgba(30, 41, 59, 0.95) !important;
        border: 2px solid rgba(148, 163, 184, 0.4) !important;
        border-radius: 12px !important;
        color: #ffffff !important;
        padding: 0.875rem !important;
        font-size: 1rem !important;
        line-height: 1.6 !important;
        transition: all 0.2s ease !important;
    }
    
    .stTextArea textarea::placeholder {
        color: #94a3b8 !important;
        opacity: 1 !important;
    }
    
    .stTextArea textarea:focus, .stTextInput input:focus {
        border-color: #60a5fa !important;
        box-shadow: 0 0 0 4px rgba(59, 130, 246, 0.2) !important;
        background: rgba(30, 41, 59, 1) !important;
        outline: none !important;
    }
    
    /* Failų įkėlimas */
    [data-testid="stFileUploader"] {
        background: rgba(30, 41, 59, 0.6) !important;
        border: 2px dashed rgba(148, 163, 184, 0.5) !important;
        border-radius: 16px !important;
        padding: 2rem !important;
        transition: all 0.3s ease !important;
    }
    
    [data-testid="stFileUploader"]:hover {
        border-color: #60a5fa !important;
        background: rgba(30, 41, 59, 0.8) !important;
    }
    
    [data-testid="stFileUploader"] label {
        color: #f1f5f9 !important;
        font-weight: 600 !important;
    }
    
    [data-testid="stFileUploader"] small {
        color: #cbd5e1 !important;
    }
    
    /* Įkelto failo pavadinimas */
    [data-testid="stFileUploader"] [data-testid="stFileUploaderFileName"] {
        color: #e2e8f0 !important;
        font-weight: 500 !important;
        font-size: 0.95rem !important;
    }
    
    /* Failo dydis*/
    [data-testid="stFileUploader"] [data-testid="stFileUploaderFileSize"] {
        color: #cbd5e1 !important;
        font-size: 0.85rem !important;
    }
    
    /* Browse files mygtukas */
    [data-testid="stFileUploader"] button {
        background: rgba(30, 41, 59, 0.9) !important;
        color: #f1f5f9 !important;
        border: 2px solid rgba(148, 163, 184, 0.4) !important;
        border-radius: 8px !important;
        padding: 0.5rem 1.5rem !important;
        font-weight: 600 !important;
    }
    
    [data-testid="stFileUploader"] button:hover {
        border-color: #60a5fa !important;
        background: rgba(30, 41, 59, 1) !important;
    }
    
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(30, 41, 59, 0.6);
        padding: 0.5rem;
        border-radius: 12px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: transparent;
        border-radius: 8px;
        color: #cbd5e1;
        font-weight: 600;
        padding: 0.75rem 1.5rem;
        border: none;
        transition: all 0.2s ease;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background: rgba(59, 130, 246, 0.1);
        color: #f1f5f9;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%) !important;
        color: white !important;
    }
    
    .streamlit-expanderHeader {
        background: rgba(71, 85, 105, 1) !important;
        border-radius: 12px !important;
        border: 2px solid rgba(148, 163, 184, 0.5) !important;
        color: #ffffff !important;
        font-weight: 600 !important;
        padding: 1rem 1.5rem !important;
        transition: all 0.2s ease !important;
    }
    
    .streamlit-expanderHeader:hover {
        background: rgba(100, 116, 139, 1) !important;
        border-color: #60a5fa !important;
    }
    
    .streamlit-expanderContent {
        background: rgba(30, 41, 59, 0.95) !important;
        border: 2px solid rgba(148, 163, 184, 0.3) !important;
        border-top: none !important;
        border-radius: 0 0 12px 12px !important;
        padding: 1.5rem !important;
    }
    
    .streamlit-expanderContent pre {
        background: rgba(15, 23, 42, 0.95) !important;
        border: 1px solid rgba(148, 163, 184, 0.3) !important;
        border-radius: 8px !important;
        padding: 1rem !important;
        color: #e2e8f0 !important;
    }
    
    .streamlit-expanderContent code {
        color: #cbd5e1 !important;
        font-size: 0.9rem !important;
        line-height: 1.6 !important;
    }
    
    .stProgress > div > div {
        background: linear-gradient(90deg, #3b82f6 0%, #8b5cf6 100%) !important;
        height: 8px !important;
    }
    
    /* Success/error/warning žinutės */
    .stSuccess, .stError, .stWarning, .stInfo {
        background: rgba(30, 41, 59, 0.8) !important;
        border-radius: 12px !important;
        border-left: 4px solid !important;
        padding: 1rem 1.5rem !important;
        color: #ffffff !important;
        font-weight: 500 !important;
        font-size: 1rem !important;
    }
    
    .stSuccess {
        border-left-color: #10b981 !important;
        background: rgba(16, 185, 129, 0.15) !important;
    }
    
    .stError {
        border-left-color: #ef4444 !important;
        background: rgba(239, 68, 68, 0.15) !important;
    }
    
    .stWarning {
        border-left-color: #f59e0b !important;
        background: rgba(245, 158, 11, 0.15) !important;
        color: #fbbf24 !important;
        font-weight: 600 !important;
    }
    
    .stInfo {
        border-left-color: #3b82f6 !important;
        background: rgba(59, 130, 246, 0.15) !important;
    }
    
    [data-testid="stStatusWidget"] {
        background: rgba(30, 41, 59, 0.8) !important;
        border-radius: 12px !important;
        border: 1px solid rgba(148, 163, 184, 0.3) !important;
    }
    
    [data-baseweb="select"] {
        background: rgba(30, 41, 59, 0.95) !important;
        border-radius: 12px !important;
    }
    
    [data-baseweb="select"] > div {
        background: rgba(30, 41, 59, 0.95) !important;
        border: 2px solid rgba(148, 163, 184, 0.4) !important;
        color: #ffffff !important;
    }
    
    hr {
        border-color: rgba(148, 163, 184, 0.3) !important;
        margin: 2rem 0 !important;
    }
    
    [data-testid="stMetric"] {
        background: rgba(30, 41, 59, 0.8) !important;
        padding: 1.5rem !important;
        border-radius: 12px !important;
        border: 2px solid rgba(148, 163, 184, 0.3) !important;
    }
    
    [data-testid="stMetricLabel"] {
        color: #cbd5e1 !important;
        font-size: 0.95rem !important;
        font-weight: 600 !important;
    }
    
    [data-testid="stMetricValue"] {
        color: #ffffff !important;
        font-size: 2.5rem !important;
        font-weight: 700 !important;
    }
    
    /* Dataframe */
    [data-testid="stDataFrame"] {
        background: rgba(30, 41, 59, 0.9) !important;
        border-radius: 12px !important;
        border: 2px solid rgba(148, 163, 184, 0.3) !important;
    }
    
    [data-testid="stDataFrame"] table {
        color: #f1f5f9 !important;
    }
    
    [data-testid="stDataFrame"] th {
        background: rgba(71, 85, 105, 0.9) !important;
        color: #ffffff !important;
        font-weight: 600 !important;
        padding: 1rem !important;
    }
    
    [data-testid="stDataFrame"] td {
        background: rgba(30, 41, 59, 0.8) !important;
        color: #f1f5f9 !important;
        padding: 0.875rem !important;
        border-bottom: 1px solid rgba(148, 163, 184, 0.2) !important;
    }
    
    .score-high {
        color: #10b981 !important;
        font-weight: 700 !important;
        text-shadow: 0 0 10px rgba(16, 185, 129, 0.3);
    }
    
    .score-medium {
        color: #f59e0b !important;
        font-weight: 700 !important;
        text-shadow: 0 0 10px rgba(245, 158, 11, 0.3);
    }
    
    .score-low {
        color: #ef4444 !important;
        font-weight: 700 !important;
        text-shadow: 0 0 10px rgba(239, 68, 68, 0.3);
    }
    
    [data-testid="stImage"] {
        border-radius: 12px;
        overflow: hidden;
        border: 2px solid rgba(148, 163, 184, 0.3);
        box-shadow: 0 8px 16px rgba(0, 0, 0, 0.5);
    }
    
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: #1e293b;
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: #475569;
        border-radius: 4px;
        transition: background 0.2s ease;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #64748b;
    }
    
    /* Markdown Content */
    .stMarkdown {
        color: #f1f5f9 !important;
        line-height: 1.8 !important;
        font-size: 1rem !important;
    }
    
    .stMarkdown p {
        color: #f1f5f9 !important;
        line-height: 1.8 !important;
        margin-bottom: 1rem !important;
    }
    
    .stMarkdown strong {
        color: #ffffff !important;
        font-weight: 600 !important;
    }
    
    .stMarkdown ul, .stMarkdown ol {
        color: #f1f5f9 !important;
        line-height: 1.8 !important;
        padding-left: 1.5rem !important;
    }
    
    .stMarkdown li {
        color: #f1f5f9 !important;
        margin-bottom: 0.5rem !important;
    }
    
    .stMarkdown h1, .stMarkdown h2, .stMarkdown h3 {
        color: #ffffff !important;
        margin-top: 1.5rem !important;
        margin-bottom: 1rem !important;
    }
    
    .stMarkdown code {
        background: rgba(59, 130, 246, 0.2) !important;
        color: #60a5fa !important;
        padding: 0.2rem 0.5rem !important;
        border-radius: 4px !important;
        font-size: 0.95em !important;
    }
    
    .caption {
        color: #cbd5e1 !important;
        font-size: 0.875rem !important;
    }
    
    label {
        color: #ffffff !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
    }
    
    [data-testid="stSpinner"] > div {
        border-color: #3b82f6 !important;
    }
    
    .user-info-bar {
        background: linear-gradient(135deg, #2d3748 0%, #1a202c 100%);
        padding: 15px 25px;
        border-radius: 10px;
        margin-bottom: 15px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 15px;
    }
    
    .user-email {
        color: #e2e8f0 !important;
        font-size: 0.95rem;
        font-weight: 500;
    }
    
    .user-badge {
        display: inline-block;
        padding: 8px 20px;
        border-radius: 25px;
        font-weight: 700;
        font-size: 14px;
        letter-spacing: 0.5px;
        text-transform: uppercase;
    }
    
    .user-badge.admin {
        background: linear-gradient(135deg, #805ad5 0%, #6b46c1 100%);
        color: white;
        box-shadow: 0 2px 4px rgba(128, 90, 213, 0.3);
    }
    
    .user-badge.user {
        background: linear-gradient(135deg, #4299e1 0%, #3182ce 100%);
        color: white;
        box-shadow: 0 2px 4px rgba(66, 153, 225, 0.3);
    }
</style>
"""


def render_header():
    return """
<div style='text-align: center; padding: 2rem 0 3rem 0;'>
    <h1 style='margin-bottom: 0.5rem;'>DI UX/UI Dizaino Vertintojas</h1>
    <p style='color: #cbd5e1; font-size: 1.1rem; font-weight: 500;'>
        Mobiliosioms aplikacijoms pritaikytas dizaino vertinimas naudojant LLM
    </p>
</div>
"""


def render_footer():
    return """
<div style='text-align: center; color: #94a3b8; font-size: 0.9rem; padding: 2rem 0;'>
    <p style='margin-bottom: 0.5rem;'>
        <strong style='color: #cbd5e1;'>Projektas:</strong> 
        Dirbtinio intelekto taikymas UX/UI dizaino vertinimui mobiliosiose aplikacijose
    </p>
    <p style='margin-bottom: 0.5rem;'>
        <strong style='color: #cbd5e1;'>Palaikomi modeliai:</strong> 
        Gemini 2.0 Flash | Claude Sonnet 4 | GPT-4o
    </p>
    <p style='font-size: 0.85rem; color: #64748b;'>
        Patarimas: Naudokite automatinį režimą geriausiam rezultatui!
    </p>
</div>
"""