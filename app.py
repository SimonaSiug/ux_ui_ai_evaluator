import streamlit as st
from PIL import Image
from datetime import datetime
from io import BytesIO
import pandas as pd

from auth import auth
from login_page import show_login_page, show_admin_dashboard

from database import db
from home_page import render_home_page

try:
    from config import DEFAULT_PROMPT, PAGE_CONFIG
except ImportError:
    DEFAULT_PROMPT = "Įvertinkite šį UI dizainą pagal UX/UI principus."
    PAGE_CONFIG = {
        "page_title": "DI UX/UI Vertintojas",
        "layout": "wide"
    }

try:
    from ai_models import (
        auto_evaluate,
        evaluate_with_gemini,
        evaluate_with_claude,
        evaluate_with_openai,
        get_available_models
    )
except ImportError as e:
    st.error(f"Nepavyko importuoti ai_models: {e}")
    st.info("Patikrinkite ar ai_models.py failas egzistuoja ir neturi sintaksės klaidų")
    st.stop()

try:
    from utils import extract_score, get_score_class, format_model_name
except ImportError as e:
    def extract_score(text):
        import re
        match = re.search(r'(\d+\.?\d*)\s*/\s*10', text)
        return float(match.group(1)) if match else None
    
    def get_score_class(score):
        if score >= 8:
            return 'score-excellent'
        elif score >= 6:
            return 'score-good'
        elif score >= 4:
            return 'score-fair'
        else:
            return 'score-poor'
    
    def format_model_name(model):
        return model

try:
    from ui_components import CUSTOM_CSS, render_header, render_footer
except ImportError as e:
    CUSTOM_CSS = ""
    def render_header():
        return "<h1>DI UX/UI Vertintojas</h1>"
    def render_footer():
        return "<p style='text-align: center; color: #666;'>© 2024</p>"

st.set_page_config(**PAGE_CONFIG)


if CUSTOM_CSS:
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'user' not in st.session_state:
    st.session_state.user = None
if 'evaluation_history' not in st.session_state:
    st.session_state.evaluation_history = []
if 'show_login_form' not in st.session_state:
    st.session_state.show_login_form = False

if not st.session_state.logged_in:
    st.markdown(render_header(), unsafe_allow_html=True)

    show_login_page()
    
    st.markdown(render_footer(), unsafe_allow_html=True)
    st.stop()

current_user = st.session_state.user
is_admin = current_user['role'] == 'admin'

st.markdown(render_header(), unsafe_allow_html=True)

role_text = "Administratorius" if is_admin else "Vartotojas"
role_class = "admin" if is_admin else "user"

st.markdown(f"""
<div class="user-info-bar">
    <span class="user-badge {role_class}">{role_text}</span>
    <span class="user-email">{current_user['email']}</span>
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns([3, 1, 1])
with col3:
    if st.button("Atsijungti", width='stretch'):
        st.session_state.logged_in = False
        st.session_state.user = None
        st.session_state.evaluation_history = []
        st.rerun()

st.divider()

with st.sidebar:
    st.markdown("### Nustatymai")
    st.markdown("#### DI modelis")
    
    try:
        model_options = get_available_models()
    except Exception as e:
        st.error(f"Klaida gaunant modelius: {e}")
        model_options = ["Automatinis (Rekomenduojama)"]
    
    if len(model_options) == 1:
        st.error("Nėra sukonfigūruotų API raktų!")
        st.info("Pridėkite API raktus į .env failą")
        selected_model = None
    else:
        selected_model = st.selectbox(
            "Pasirinkite DI modelį:",
            model_options,
            help="Automatinis režimas automatiškai pasirenka geriausią modelį"
        )
    
    st.divider()
    
    if selected_model:
        if "Automatinis" in selected_model:
            st.info("Automatinis režimas analizuos su visais prieinamais modeliais ir parodys geriausią rezultatą")
        else:
            st.success(f"Pasirinktas modelis: {selected_model}")
    
    st.divider()
    
    st.markdown("#### Patarimai")
    st.caption("• Automatinis režimas idealus, jei neapsisprendėte dėl DI")
    st.caption("• Įkelkite savo mobiliosios aplikacijos UI dizainą")
    st.caption("• Užduokite konkrečius klausimus tikslesniam vertinimui")
    st.caption("• Gaukite detalias UX/UI įžvalgas per kelias sekundes")


if is_admin:
    try:
        show_admin_dashboard()
    except Exception as e:
        st.error(f"administratoriaus valdymo skydelio klaida: {e}")
else:
    tabs = st.tabs(["Pradžia", "Naujas Vertinimas", "Mano Istorija", "Statistika"])
    tab_home, tab1, tab2, tab3 = tabs
    
    with tab_home:
        st.markdown(render_home_page(), unsafe_allow_html=True)
    
    with tab1:
        st.markdown("### 1. Įkelkite dizaino paveiksliuką")
        
        uploaded_image = st.file_uploader(
            "Įkelti UI dizainą",
            type=["png", "jpg", "jpeg"],
            help="Palaikomi formatai: PNG, JPG, JPEG (maks. 10MB)"
        )
        
        selected_image = None
        image_bytes = None
        image_mime_type = None
        image_name = None
        image_valid = False
        
        if uploaded_image:
            image_bytes = uploaded_image.read()
            uploaded_image.seek(0)
            image_mime_type = uploaded_image.type
            image_name = uploaded_image.name
            
            try:
                selected_image = Image.open(BytesIO(image_bytes))
                
                try:
                    from image_validation import validate_image_basic, validate_image_with_ai, should_skip_validation
                    
                    basic_valid, basic_msg = validate_image_basic(image_bytes)
                    
                    if not basic_valid:
                        st.error(basic_msg)
                        selected_image = None
                    else:
                        if not should_skip_validation():
                            with st.spinner("Tikrinama ar tai mobiliosios aplikacijos dizainas..."):
                                ai_valid, ai_msg = validate_image_with_ai(image_bytes, image_mime_type)
                            
                            if ai_valid:
                                st.success(ai_msg)
                                image_valid = True
                            else:
                                st.error(ai_msg)
                                st.warning("Prašome įkelti mobiliosios aplikacijos UI dizaino paveikslėlį.")
                                selected_image = None
                                image_valid = False
                        else:
                            image_valid = True
                            st.info(basic_msg)
                    
                except ImportError:
                    image_valid = True
                    st.info("Patvirtinimas praleistas - modulis nerastas")
            
            except Exception as e:
                st.error(f"Klaida apdorojant paveikslėlį: {e}")
                selected_image = None
                image_valid = False
            
            if selected_image and image_valid:
                col1, col2, col3 = st.columns([1, 2, 1])
                with col2:
                    st.image(
                        selected_image,
                        caption=f"Pasirinktas: {image_name}",
                        width='stretch'
                    )
        
        st.divider()
        
        st.markdown("### 2. Įveskite klausimą (neprivaloma)")
        
        user_question = st.text_area(
            "Konkretus klausimas arba pagrindinė problema:",
            placeholder="Pavyzdžiai:\n• Ar spalvų paletė atitinka prieinamumo standartus?\n• Ar CTA mygtukas pakankamai matomas?\n• Kaip įvertintumėte tipografijos hierarchiją?\n• Ar navigacija intuityvi?",
            height=180,
            help="Palikite tuščią bendrą UX/UI vertinimui"
        )
        
        with st.expander("Peržiūrėti užklausą"):
            if user_question.strip():
                st.info(user_question)
            else:
                st.code(DEFAULT_PROMPT, language=None)
        
        st.divider()
        
        st.markdown("### 3. Pradėti vertinimą")
        
        evaluate_btn = st.button(
            "VERTINTI DIZAINĄ",
            type="primary",
            width='stretch',
            disabled=not (selected_image and image_valid and selected_model)
        )
        
        if not uploaded_image:
            st.warning("Pirmiausia įkelkite paveiksliuką")
        elif not image_valid:
            st.warning("Įkelkite tinkamą mobiliosios aplikacijos UI dizaino paveikslėlį")
        elif not selected_model:
            st.warning("Pasirinkite DI modelį nustatymuose")
        
        if evaluate_btn and selected_image and selected_model:
            st.divider()
            st.markdown("### Vertinimo rezultatai")
            
            final_prompt = user_question.strip() if user_question.strip() else DEFAULT_PROMPT
            
            try:
                if "Automatinis" in selected_model:
                    with st.spinner("DI analizuoja jūsų dizainą su keliais modeliais..."):
                        result, model_name, all_results = auto_evaluate(image_bytes, image_mime_type, final_prompt)
                    
                    if result and model_name:
                        st.success(f"Vertinimas baigtas! Geriausias rezultatas iš: **{model_name}**")
                        tried_models = ", ".join(all_results.keys())
                        st.info(f"Analizuota su: {tried_models}")
                    else:
                        st.error("Visi DI modeliai neveikia. Patikrinkite API raktus.")
                        result = None
                        model_name = None
                else:
                    model_name = format_model_name(selected_model)
                    
                    with st.spinner(f"{selected_model} analizuoja jūsų dizainą..."):
                        if "Gemini" in selected_model:
                            result = evaluate_with_gemini(image_bytes, image_mime_type, final_prompt)
                        elif "Claude" in selected_model:
                            result = evaluate_with_claude(image_bytes, image_mime_type, final_prompt)
                        elif "GPT" in selected_model:
                            result = evaluate_with_openai(image_bytes, image_mime_type, final_prompt)
                        else:
                            result = None
                    
                    if result:
                        st.success("Vertinimas sėkmingai baigtas!")
                    else:
                        st.error(f"{model_name} nepavyko. Patikrinkite API raktą.")
            except Exception as e:
                st.error(f"Vertinimo klaida: {e}")
                result = None
                model_name = None
            
            if result and model_name:
                with st.expander(f"{model_name} vertinimas", expanded=True):
                    score = extract_score(result)
                    
                    if score:
                        col1, col2, col3 = st.columns([1, 2, 1])
                        with col2:
                            score_class = get_score_class(score)
                            st.markdown(
                                f"<h1 style='text-align: center;' class='{score_class}'>"
                                f"{score:.1f}/10</h1>",
                                unsafe_allow_html=True
                            )
                            st.markdown(
                                f"<p style='text-align: center; color: #94a3b8; font-size: 1.1rem;'>"
                                f"Bendras įvertinimas pagal <strong>{model_name}</strong></p>",
                                unsafe_allow_html=True
                            )
                        st.divider()
                    
                    st.markdown(result)
                
                evaluation_entry = {
                    'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    'image_name': image_name,
                    'custom_question': user_question.strip() if user_question.strip() else "Standartinis vertinimas",
                    'model': model_name,
                    'result': result,
                    'score': score if score else 'N/A'
                }

                st.session_state.evaluation_history.append(evaluation_entry)

                try:
                    auth.save_user_evaluation(current_user['id'], evaluation_entry)
                    st.info("Vertinimas išsaugotas į jūsų istoriją!")
                except Exception as e:
                    st.warning(f"Nepavyko išsaugoti į DB: {e}")

        with tab2:
            st.markdown("### Mano Vertinimų Istorija")
            
            try:
                user_evaluations = auth.get_user_evaluations(current_user['id'])
            except Exception as e:
                st.error(f"Klaida gaunant istoriją: {e}")
                user_evaluations = []
            
            if user_evaluations:
                col1, col2 = st.columns([3, 1])
                with col2:
                    if st.button(" Išvalyti mano istoriją", width='stretch'):
                        st.session_state.show_user_clear_confirmation = True
                        st.rerun()
                
                if st.session_state.get('show_user_clear_confirmation', False):
                    st.warning("**Ar tikrai norite ištrinti visą savo vertinimų istoriją?** Šis veiksmas yra negrįžtamas!")
                    col_a, col_b = st.columns(2)
                    with col_a:
                        if st.button("✓ Taip, išvalyti", key="user_confirm_yes_clear", width='stretch'):
                            if auth.clear_user_history(current_user['id']):
                                st.session_state.evaluation_history = []
                                st.session_state.show_user_clear_confirmation = False
                                st.success("✓ Jūsų istorija išvalyta!")
                                st.rerun()
                            else:
                                st.error("Nepavyko išvalyti istorijos")
                    with col_b:
                        if st.button("✗ Ne, atšaukti", key="user_confirm_no_clear", width='stretch'):
                            st.session_state.show_user_clear_confirmation = False
                            st.rerun()
                
                st.divider()
                
                for idx, entry in enumerate(user_evaluations):
                    score_display = f" {entry[6]}/10" if entry[6] is not None else ""
                    expander_title = f"**#{idx+1}** - {entry[3]} {score_display} | {entry[2]}"
                    
                    with st.expander(expander_title, expanded=False):
                        st.markdown(f"**Klausimas:** {entry[4] if entry[4] else 'Standartinis vertinimas'}")
                        st.markdown(f"**Modelis:** {entry[5]}")
                        
                        if entry[6] is not None:
                            score = float(entry[6])
                            score_class = get_score_class(score)
                            st.markdown(
                                f"**Bendras įvertinimas:** <span class='{score_class}'>{score:.1f}/10</span>",
                                unsafe_allow_html=True
                            )
                        
                        st.divider()
                        st.markdown(entry[7])
            else:
                st.info("Dar neturite išsaugotų vertinimų. Pradėkite vertinti dizainus!")
        
        with tab3:
            st.markdown("### Mano Statistika")
            
            try:
                user_evals = auth.get_user_evaluations(current_user['id'])
            except Exception as e:
                st.error(f"Klaida: {e}")
                user_evals = []
            
            if user_evals:
                scores = [e[6] for e in user_evals if e[6] is not None]
                models = [e[5] if e[5] else 'Nežinomas modelis' for e in user_evals]
                
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.metric("Viso vertinimu", len(user_evals))
                
                with col2:
                    avg_score = sum(scores) / len(scores) if scores else 0
                    st.metric("Vidutinis balas", f"{avg_score:.1f}/10" if scores else "N/A")
                
                with col3:
                    best_score = max(scores) if scores else 0
                    st.metric("Geriausias", f"{best_score:.1f}/10" if scores else "N/A")
                
                with col4:
                    worst_score = min(scores) if scores else 0
                    st.metric("Blogiausias", f"{worst_score:.1f}/10" if scores else "N/A")
                
                st.divider()
                
                if models:
                    st.markdown("#### Naudoti modeliai")
                    model_counts = {}
                    for model in models:
                        model_counts[model] = model_counts.get(model, 0) + 1
                    
                    models_df = pd.DataFrame(
                        list(model_counts.items()),
                        columns=['Modelis', 'Kiekis']
                    )
                    st.dataframe(models_df, width='stretch')
                
                st.divider()
                
                st.markdown("#### Eksportuoti duomenis")
                
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    if st.button("Eksportuoti CSV", width='stretch'):
                        try:
                            export_data = []
                            for eval in user_evals:
                                export_data.append({
                                    'Data': eval[2],
                                    'Paveiksliukas': eval[3],
                                    'Klausimas': eval[4] or 'Standartinis',
                                    'Modelis': eval[5],
                                    'Balas': eval[6] if eval[6] else 'N/A',
                                    'Rezultatas': eval[7][:200] + '...' if len(eval[7]) > 200 else eval[7]
                                })
                            
                            df = pd.DataFrame(export_data)
                            csv = df.to_csv(index=False, encoding='utf-8-sig')
                            
                            st.download_button(
                                label="Atsisiųsti CSV",
                                data=csv,
                                file_name=f"vertinimai_{current_user['email']}_{datetime.now().strftime('%Y%m%d')}.csv",
                                mime="text/csv"
                            )
                        except Exception as e:
                            st.error(f"Klaida: {e}")
                
                with col2:
                    if st.button("Eksportuoti Excel", width='stretch'):
                        try:
                            from io import BytesIO
                            
                            export_data = []
                            for eval in user_evals:
                                export_data.append({
                                    'Data': eval[2],
                                    'Paveiksliukas': eval[3],
                                    'Klausimas': eval[4] or 'Standartinis',
                                    'Modelis': eval[5],
                                    'Balas': eval[6] if eval[6] else 'N/A',
                                    'Rezultatas': eval[7][:500] + '...' if len(eval[7]) > 500 else eval[7]
                                })
                            
                            df = pd.DataFrame(export_data)
                            
                            buffer = BytesIO()
                            with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
                                df.to_excel(writer, sheet_name='Vertinimai', index=False)
                            
                            st.download_button(
                                label="Atsisiųsti Excel",
                                data=buffer.getvalue(),
                                file_name=f"vertinimai_{current_user['email']}_{datetime.now().strftime('%Y%m%d')}.xlsx",
                                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                            )
                        except Exception as e:
                            st.error(f"Klaida: {e}")
                
                with col3:
                    if st.button("Generuoti Ataskaitą", width='stretch'):
                        try:
                            # PDF ataskaita
                            from reportlab.lib.pagesizes import A4
                            from reportlab.lib import colors
                            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
                            from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
                            from reportlab.lib.units import cm
                            from reportlab.pdfbase import pdfmetrics
                            from reportlab.pdfbase.ttfonts import TTFont
                            
                            try:
                                pdfmetrics.registerFont(TTFont('DejaVu', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
                                pdfmetrics.registerFont(TTFont('DejaVuBold', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
                                default_font = 'DejaVu'
                                bold_font = 'DejaVuBold'
                            except:
                                default_font = 'Helvetica'
                                bold_font = 'Helvetica-Bold'
                            
                            buffer = BytesIO()
                            doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=2*cm, leftMargin=2*cm, topMargin=2*cm, bottomMargin=2*cm)
                            
                            story = []
                            styles = getSampleStyleSheet()
                            
                            title_style = ParagraphStyle(
                                'CustomTitle',
                                parent=styles['Heading1'],
                                fontSize=24,
                                textColor=colors.HexColor('#2d3748'),
                                spaceAfter=30,
                                alignment=1 
                            )
                            
                            story.append(Paragraph("UI/UX Vertinimu Ataskaita", title_style))
                            story.append(Spacer(1, 0.5*cm))
                            
                            info_data = [
                                ['Vartotojas:', current_user['email']],
                                ['Data:', datetime.now().strftime('%Y-%m-%d %H:%M')],
                                ['Viso vertinimu:', str(len(user_evals))],
                                ['Vidutinis balas:', f"{avg_score:.1f}/10" if scores else 'N/A'],
                                ['Geriausias balas:', f"{best_score:.1f}/10" if scores else 'N/A'],
                                ['Blogiausias balas:', f"{worst_score:.1f}/10" if scores else 'N/A']
                            ]
                            
                            info_table = Table(info_data, colWidths=[5*cm, 10*cm])
                            info_table.setStyle(TableStyle([
                                ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#f7fafc')),
                                ('TEXTCOLOR', (0, 0), (-1, -1), colors.HexColor('#2d3748')),
                                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                                ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
                                ('FONTSIZE', (0, 0), (-1, -1), 10),
                                ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
                                ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#e2e8f0'))
                            ]))
                            
                            story.append(info_table)
                            story.append(Spacer(1, 1*cm))
                            
                            if models:
                                story.append(Paragraph("Naudoti Modeliai", styles['Heading2']))
                                story.append(Spacer(1, 0.3*cm))
                                
                                model_data = [['Modelis', 'Kiekis']]
                                for model, count in model_counts.items():
                                    model_data.append([model, str(count)])
                                
                                model_table = Table(model_data, colWidths=[10*cm, 5*cm])
                                model_table.setStyle(TableStyle([
                                    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4a5568')),
                                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                                    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                                    ('FONTSIZE', (0, 0), (-1, 0), 12),
                                    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                                    ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#f7fafc')),
                                    ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#e2e8f0'))
                                ]))
                                
                                story.append(model_table)
                                story.append(Spacer(1, 1*cm))
                            
                            story.append(Paragraph("Vertinimu Istorija", styles['Heading2']))
                            story.append(Spacer(1, 0.3*cm))
                            
                            eval_data = [['#', 'Data', 'Paveiksliukas', 'Modelis', 'Balas']]
                            for idx, eval in enumerate(user_evals[:20], 1):  
                                eval_data.append([
                                    str(idx),
                                    eval[2][:16],
                                    eval[3][:25] + '...' if len(eval[3]) > 25 else eval[3],
                                    eval[5][:20],
                                    f"{eval[6]:.1f}" if eval[6] else 'N/A'
                                ])
                            
                            eval_table = Table(eval_data, colWidths=[1*cm, 3.5*cm, 5*cm, 4*cm, 1.5*cm])
                            eval_table.setStyle(TableStyle([
                                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4a5568')),
                                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                                ('FONTSIZE', (0, 0), (-1, -1), 9),
                                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                                ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#f7fafc')),
                                ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#e2e8f0')),
                                ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#ffffff'), colors.HexColor('#f7fafc')])
                            ]))
                            
                            story.append(eval_table)
                            
                            if len(user_evals) > 20:
                                story.append(Spacer(1, 0.5*cm))
                                story.append(Paragraph(f"... ir dar {len(user_evals) - 20} vertinimų", styles['Normal']))
                            
                            doc.build(story)
                            
                            st.download_button(
                                label="Atsisiųsti PDF Ataskaitą",
                                data=buffer.getvalue(),
                                file_name=f"ataskaita_{current_user['email']}_{datetime.now().strftime('%Y%m%d')}.pdf",
                                mime="application/pdf"
                            )
                            
                        except ImportError:
                            st.error("Reikalinga 'reportlab' biblioteka. Įdiekite: pip install reportlab")
                        except Exception as e:
                            st.error(f"Klaida generuojant ataskaitą: {e}")
            else:
                st.info("Dar neturite statistikos. Pradėkite vertinti dizainus!")
        
# Poraštė
st.divider()
st.markdown(render_footer(), unsafe_allow_html=True)