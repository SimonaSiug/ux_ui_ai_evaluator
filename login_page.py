"""
Login ir registracijos puslapiai
"""
import streamlit as st
from auth import auth


def show_login_page():
    from home_page import render_landing_page
    
    if not st.session_state.get('show_login_form', False):
        render_landing_page()
    else:
        st.markdown("<div style='height: 3rem;'></div>", unsafe_allow_html=True)
        show_login_form()
    
def show_login_form(): #prisijungimas/registracija
    
    if st.button("← Grįžti", key="back_to_landing"):
        st.session_state.show_login_form = False
        st.rerun()
    
    st.markdown("""
    <div style='text-align: center; padding: 2rem 0;'>
        <h1 style='font-size: 3rem; margin-bottom: 1rem;'>Prisijungimas</h1>
    </div>
    """, unsafe_allow_html=True)
    
    tab1, tab2 = st.tabs(["Prisijungti", "Registruotis"])
    
    with tab1:
        with st.form("login_form"):
            st.markdown("### Prisijungimas")
            email = st.text_input("El. paštas", placeholder="vardas@example.com")
            password = st.text_input("Slaptažodis", type="password")
            
            submit = st.form_submit_button(
                "PRISIJUNGTI",
                width='stretch',
                type="primary"
            )
            
            if submit:
                if email and password:
                    success, result = auth.login_user(email, password)
                    
                    if success:
                        st.session_state.user = result
                        st.session_state.logged_in = True
                        st.session_state.show_login_form = False  # Reset login form state
                        st.success(f"Sveiki, {result['email']}!")
                        st.rerun()
                    else:
                        st.error(result)
                else:
                    st.warning("Užpildykite visus laukus")
    
    with tab2:
        with st.form("register_form"):
            st.markdown("### Registracija")
            reg_email = st.text_input("El. paštas", placeholder="vardas@example.com", key="reg_email")
            reg_password = st.text_input("Slaptažodis", type="password", key="reg_password")
            reg_password2 = st.text_input("Pakartoti slaptažodį", type="password", key="reg_password2")
            
            submit_reg = st.form_submit_button(
                "REGISTRUOTIS", 
                width='stretch',
                type="primary"
            )
            
            if submit_reg:
                if reg_email and reg_password and reg_password2:
                    if reg_password != reg_password2:
                        st.error("Slaptažodžiai nesutampa")
                    elif len(reg_password) < 6:
                        st.error("Slaptažodis turi būti bent 6 simbolių")
                    else:
                        success, message = auth.register_user(reg_email, reg_password)
                        
                        if success:
                            st.success(message)
                            st.info("Dabar galite prisijungti!")
                        else:
                            st.error(message)
                else:
                    st.warning("Užpildykite visus laukus")


def show_admin_dashboard():
    
    import pandas as pd
    from datetime import datetime, timedelta
    from io import BytesIO
    
    st.markdown("##  Administratoriaus Valdymo Skydelis")
    st.markdown("###  Sistemos Statistika")
    
    try:
        users = auth.get_all_users()
        all_evaluations = []
        
        for user in users:
            user_evals = auth.get_user_evaluations(user[0])
            for eval in user_evals:
                all_evaluations.append({
                    'user_id': user[0],
                    'user_email': user[1],
                    'timestamp': eval[2],
                    'model': eval[5],
                    'score': eval[6],
                    'is_blacklisted': user[5]
                })
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Viso Vartotojų", len(users))
        
        with col2:
            active_users = len([u for u in users if not u[5]])  # ne blacklisted
            st.metric("Aktyvūs Vartotojai", active_users)
        
        with col3:
            blacklisted = len([u for u in users if u[5]])
            st.metric("Užblokuoti", blacklisted, delta=f"-{blacklisted}" if blacklisted > 0 else "0")
        
        with col4:
            st.metric("Viso Vertinimų", len(all_evaluations))
        
        st.divider()
        
        st.markdown("###  Filtrai ir Paieška")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            models_list = list(set([e['model'] for e in all_evaluations])) if all_evaluations else []
            selected_model = st.selectbox(
                "Filtruoti pagal DI modelį:",
                ["Visi modeliai"] + models_list,
                key="admin_model_filter"
            )
        
        with col2:
            date_filter = st.selectbox(
                "Laikotarpis:",
                ["Visas laikas", "Šiandien", "Paskutinės 7 dienos", "Paskutinės 30 dienų"],
                key="admin_date_filter"
            )
        
        with col3:
            status_filter = st.selectbox(
                "Vartotojų statusas:",
                ["Visi", "Aktyvūs", "Užblokuoti"],
                key="admin_status_filter"
            )
        
        filtered_evals = all_evaluations.copy()
        
        if selected_model != "Visi modeliai":
            filtered_evals = [e for e in filtered_evals if e['model'] == selected_model]
        
        if status_filter == "Aktyvūs":
            filtered_evals = [e for e in filtered_evals if not e['is_blacklisted']]
        elif status_filter == "Užblokuoti":
            filtered_evals = [e for e in filtered_evals if e['is_blacklisted']]
        
        if date_filter != "Visas laikas":
            now = datetime.now()
            if date_filter == "Šiandien":
                filtered_evals = [e for e in filtered_evals if e['timestamp'].startswith(now.strftime('%Y-%m-%d'))]
            elif date_filter == "Paskutinės 7 dienos":
                week_ago = (now - timedelta(days=7)).strftime('%Y-%m-%d')
                filtered_evals = [e for e in filtered_evals if e['timestamp'] >= week_ago]
            elif date_filter == "Paskutinės 30 dienų":
                month_ago = (now - timedelta(days=30)).strftime('%Y-%m-%d')
                filtered_evals = [e for e in filtered_evals if e['timestamp'] >= month_ago]
        
        st.info(f" Rasta vertinimų: **{len(filtered_evals)}**")
        
        st.divider()
        
        st.markdown("###  DI Modelių Naudojimo Statistika")
        
        if filtered_evals:
            model_counts = {}
            for eval in filtered_evals:
                model = eval['model']
                model_counts[model] = model_counts.get(model, 0) + 1
            
            models_df = pd.DataFrame([
                {'Modelis': model, 'Naudojimų skaičius': count, 'Procentai': f"{(count/len(filtered_evals)*100):.1f}%"}
                for model, count in sorted(model_counts.items(), key=lambda x: x[1], reverse=True)
            ])
            
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.dataframe(models_df, width='stretch', hide_index=True)
            
            with col2:
                top_model = max(model_counts.items(), key=lambda x: x[1])
                st.metric("Populiariausias modelis", top_model[0], f"{top_model[1]} naudojimų")
        else:
            st.info("Nėra duomenų pagal pasirinktus filtrus")
        
        st.divider()
        
        st.markdown("###  Ataskaitų Generavimas")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button(" Eksportuoti Vartotojus (CSV)", width='stretch', key="export_users_csv"):
                try:
                    users_data = []
                    for user in users:
                        user_eval_count = len([e for e in all_evaluations if e['user_id'] == user[0]])
                        users_data.append({
                            'El. paštas': user[1],
                            'Rolė': user[2],
                            'Sukurtas': user[3],
                            'Paskutinis prisijungimas': user[4] or 'Niekada',
                            'Statusas': 'Užblokuotas' if user[5] else 'Aktyvus',
                            'Blokavimo priežastis': user[6] or '-',
                            'Vertinimų skaičius': user_eval_count
                        })
                    
                    df = pd.DataFrame(users_data)
                    csv = df.to_csv(index=False, encoding='utf-8-sig')
                    
                    st.download_button(
                        label="⬇ Atsisiųsti Vartotojų Sąrašą",
                        data=csv,
                        file_name=f"vartotojai_{datetime.now().strftime('%Y%m%d')}.csv",
                        mime="text/csv",
                        key="download_users_csv"
                    )
                except Exception as e:
                    st.error(f"Klaida: {e}")
        
        with col2:
            if st.button(" Eksportuoti Vertinimus (CSV)", width='stretch', key="export_evals_csv"):
                try:
                    evals_data = []
                    for eval in filtered_evals:
                        evals_data.append({
                            'Vartotojas': eval['user_email'],
                            'Data': eval['timestamp'],
                            'Modelis': eval['model'],
                            'Balas': eval['score'] if eval['score'] else 'N/A'
                        })
                    
                    df = pd.DataFrame(evals_data)
                    csv = df.to_csv(index=False, encoding='utf-8-sig')
                    
                    st.download_button(
                        label="⬇ Atsisiųsti Vertinimų Sąrašą",
                        data=csv,
                        file_name=f"vertinimai_{datetime.now().strftime('%Y%m%d')}.csv",
                        mime="text/csv",
                        key="download_evals_csv"
                    )
                except Exception as e:
                    st.error(f"Klaida: {e}")
        
        with col3:
            if st.button(" Generuoti PDF Ataskaitą", width='stretch', key="generate_pdf_report"):
                try:
                    from reportlab.lib.pagesizes import A4
                    from reportlab.lib import colors
                    from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
                    from reportlab.lib.styles import getSampleStyleSheet
                    from reportlab.lib.units import cm
                    
                    buffer = BytesIO()
                    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=2*cm, leftMargin=2*cm, topMargin=2*cm, bottomMargin=2*cm)
                    
                    story = []
                    styles = getSampleStyleSheet()
                    
                    # Antraštė
                    title = Paragraph("SISTEMOS ADMINISTRAVIMO ATASKAITA", styles['Title'])
                    story.append(title)
                    story.append(Spacer(1, 0.5*cm))
                    
                    # Data
                    date_p = Paragraph(f"Ataskaitos data: {datetime.now().strftime('%Y-%m-%d %H:%M')}", styles['Normal'])
                    story.append(date_p)
                    story.append(Spacer(1, 0.5*cm))
                    
                    # Statistika
                    stats_data = [
                        ['Metrika', 'Reikšme'],
                        ['Viso vartotoju', str(len(users))],
                        ['Aktyvus vartotojai', str(active_users)],
                        ['Užblokuoti vartotojai', str(blacklisted)],
                        ['Viso vertinimu', str(len(all_evaluations))],
                        ['Filtruotu vertinimu', str(len(filtered_evals))]
                    ]
                    
                    stats_table = Table(stats_data, colWidths=[8*cm, 7*cm])
                    stats_table.setStyle(TableStyle([
                        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4a5568')),
                        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                        ('FONTSIZE', (0, 0), (-1, 0), 12),
                        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                        ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#f7fafc')),
                        ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#e2e8f0'))
                    ]))
                    
                    story.append(stats_table)
                    story.append(Spacer(1, 1*cm))
                    
                    if model_counts:
                        story.append(Paragraph("Modeliu Naudojimas", styles['Heading2']))
                        story.append(Spacer(1, 0.3*cm))
                        
                        model_data = [['Modelis', 'Naudojimu skaicius', 'Procentai']]
                        for model, count in sorted(model_counts.items(), key=lambda x: x[1], reverse=True):
                            model_data.append([model, str(count), f"{(count/len(filtered_evals)*100):.1f}%"])
                        
                        model_table = Table(model_data, colWidths=[7*cm, 4*cm, 4*cm])
                        model_table.setStyle(TableStyle([
                            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4a5568')),
                            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                            ('FONTSIZE', (0, 0), (-1, -1), 9),
                            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                            ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#f7fafc')),
                            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#e2e8f0'))
                        ]))
                        
                        story.append(model_table)
                    
                    doc.build(story)
                    
                    st.download_button(
                        label="⬇ Atsisiųsti PDF Ataskaitą",
                        data=buffer.getvalue(),
                        file_name=f"admin_ataskaita_{datetime.now().strftime('%Y%m%d')}.pdf",
                        mime="application/pdf",
                        key="download_pdf_report"
                    )
                    
                except ImportError:
                    st.error("Reikalinga 'reportlab' biblioteka. Įdiekite: pip install reportlab")
                except Exception as e:
                    st.error(f"Klaida generuojant ataskaitą: {e}")
        
        st.divider()
        
        # Vartotojų valdymas
        st.markdown("### Vartotojų Valdymas")
        
        search_query = st.text_input(" Ieškoti vartotojo (el. paštas):", key="user_search")
        
        filtered_users = users
        if search_query:
            filtered_users = [u for u in users if search_query.lower() in u[1].lower()]
        
        if status_filter == "Aktyvūs":
            filtered_users = [u for u in filtered_users if not u[5]]
        elif status_filter == "Užblokuoti":
            filtered_users = [u for u in filtered_users if u[5]]
        
        st.caption(f"Rodoma vartotojų: {len(filtered_users)}")
        
        for user in filtered_users:
            user_id = user[0]
            email = user[1]
            role = user[2]
            created_at = user[3]
            last_login = user[4]
            is_blacklisted = user[5]
            blacklist_reason = user[6]
            
            user_eval_count = len([e for e in all_evaluations if e['user_id'] == user_id])
            
            bg_color = "#2d1f1f" if is_blacklisted else "transparent"
            
            with st.container():
                st.markdown(f"""
                <div style='background-color: {bg_color}; padding: 10px; border-radius: 5px; margin-bottom: 10px;'>
                </div>
                """, unsafe_allow_html=True)
                
                col1, col2, col3, col4, col5, col6 = st.columns([2, 1, 2, 2, 1, 1])
                
                with col1:
                    if is_blacklisted:
                        st.write(f"**{email}** 🚫")
                    else:
                        st.write(f"**{email}**")
                
                with col2:
                    role_badge = "🛡️ Admin" if role == 'admin' else "👤 User"
                    st.write(role_badge)
                
                with col3:
                    st.caption(f"Sukurtas: {created_at[:10]}")
                    st.caption(f"Vertinimų: {user_eval_count}")
                
                with col4:
                    last_login_text = last_login[:16] if last_login else "Niekada"
                    st.caption(f"Prisijungė: {last_login_text}")
                
                with col5:
                    if role != 'admin':
                        st.markdown("""
                        <style>
                        div[data-testid="column"]:nth-child(5) button {
                            white-space: nowrap !important;
                            overflow: hidden !important;
                            text-overflow: clip !important;
                        }
                        </style>
                        """, unsafe_allow_html=True)
                        
                        if is_blacklisted:
                            if st.button("Atblokuoti", key=f"unblock_user_{user_id}", width='stretch'):
                                success, message = auth.unblacklist_user(user_id)
                                if success:
                                    st.success(message)
                                    st.rerun()
                        else:
                            if st.button("Blokuoti", key=f"block_user_{user_id}", width='stretch'):
                                st.session_state[f'show_block_form_{user_id}'] = True
                                st.rerun()
                
                with col6:
                    if role != 'admin':
                        st.markdown("""
                        <style>
                        div[data-testid="column"]:nth-child(6) button {
                            white-space: nowrap !important;
                            overflow: hidden !important;
                            text-overflow: clip !important;
                        }
                        </style>
                        """, unsafe_allow_html=True)
                        
                        if st.button("Ištrinti", key=f"delete_user_{user_id}", width='stretch'):
                            st.session_state[f'confirm_delete_user_{user_id}'] = True
                            st.rerun()
                
                if f'confirm_delete_user_{user_id}' in st.session_state and st.session_state[f'confirm_delete_user_{user_id}']:
                    st.warning(f"⚠️ **Ar tikrai norite ištrinti vartotoją** `{email}`? Šis veiksmas negrįžtamas!")
                    col_a, col_b = st.columns(2)
                    with col_a:
                        if st.button("✓ Taip, ištrinti", key=f"confirm_yes_delete_{user_id}", width='stretch'):
                            success, message = auth.delete_user(user_id)
                            if success:
                                st.session_state[f'confirm_delete_user_{user_id}'] = False
                                st.success(message)
                                st.rerun()
                            else:
                                st.error(message)
                    with col_b:
                        if st.button("✗ Ne, atšaukti", key=f"confirm_no_delete_{user_id}", width='stretch'):
                            st.session_state[f'confirm_delete_user_{user_id}'] = False
                            st.rerun()
                
                if f'show_block_form_{user_id}' in st.session_state and st.session_state[f'show_block_form_{user_id}']:
                    with st.form(f"blacklist_form_{user_id}"):
                        st.markdown("**Blokavimo priežastis:**")
                        reason = st.text_area(
                            "Priežastis",
                            placeholder="Pvz.: Per daug užklausų, bandymas nulaužti sistemą, netinkamas turinys...",
                            key=f"reason_textarea_{user_id}",
                            label_visibility="collapsed"
                        )
                        
                        col_a, col_b = st.columns(2)
                        with col_a:
                            submit_block = st.form_submit_button("✓ Patvirtinti blokavimą", width='stretch')
                        with col_b:
                            cancel_block = st.form_submit_button("✗ Atšaukti", width='stretch')
                        
                        if submit_block and reason:
                            success, message = auth.blacklist_user(user_id, reason)
                            if success:
                                st.session_state[f'show_block_form_{user_id}'] = False
                                st.success(message)
                                st.rerun()
                        
                        if cancel_block:
                            st.session_state[f'show_block_form_{user_id}'] = False
                            st.rerun()
                
                # Rodyti blokavimo priežastį
                if is_blacklisted and blacklist_reason:
                    st.caption(f"🚫 Blokavimo priežastis: {blacklist_reason}")
            
            st.divider()
        
        # Sistemos valymas
        st.markdown("### ⚠️ Pavojinga Zona")
        
        with st.expander(" Sistemos valymo funkcijos", expanded=False):
            st.warning("**Dėmesio!** Šie veiksmai negrįžtami.")
            
            if st.button("🗑️ Išvalyti VISĄ vertinimų istoriją", key="clear_all_history_btn", type="secondary", width='stretch'):
                st.session_state.show_admin_clear_confirmation = True
                st.rerun()
            
            # Patvirtinimas
            if st.session_state.get('show_admin_clear_confirmation', False):
                st.error("⚠️ **Ar tikrai norite ištrinti VISĄ vertinimų istoriją?** Šis veiksmas ištrins visus vertinimus iš visų vartotojų ir yra negrįžtamas!")
                col_a, col_b = st.columns(2)
                with col_a:
                    if st.button("✓ Taip, išvalyti", key="admin_confirm_yes_clear", width='stretch'):
                        from database import db
                        if db.clear_all_user_evaluations():
                            st.session_state.show_admin_clear_confirmation = False
                            st.success("✓ Visa istorija išvalyta!")
                            st.rerun()
                with col_b:
                    if st.button("✗ Ne, atšaukti", key="admin_confirm_no_clear", width='stretch'):
                        st.session_state.show_admin_clear_confirmation = False
                        st.rerun()
    
    except Exception as e:
        st.error(f"Klaida administratoriaus valdymo skydelyje: {e}")
        import traceback
        st.code(traceback.format_exc())