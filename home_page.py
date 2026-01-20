"""
Pagrindinio puslapio turinys
"""
import streamlit as st

def render_landing_page():
    
    st.markdown("""
    <div style='text-align: center; padding: 4rem 2rem; background: linear-gradient(135deg, rgba(59, 130, 246, 0.15) 0%, rgba(139, 92, 246, 0.15) 100%); border-radius: 20px; margin-bottom: 3rem; border: 2px solid rgba(148, 163, 184, 0.3);'>
        <h1 style='font-size: 2.5rem; font-weight: 800; background: linear-gradient(135deg, #60a5fa 0%, #a78bfa 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 1.5rem; line-height: 1.3; letter-spacing: -0.02em;'>
            Dirbtinio Intelekto Taikymas UX/UI Naudotojo Sąsajos Dizaino Vertinimui
        </h1>
        <h2 style='font-size: 1.8rem; font-weight: 700; color: #a78bfa; margin-bottom: 2rem;'>
            Mobiliosiose Programėlėse
        </h2>
        <p style='font-size: 1.1rem; color: #cbd5e1; line-height: 1.7; max-width: 800px; margin: 0 auto 2.5rem auto;'>
            Automatinis dizaino vertinimas naudojant pažangiausius kalbos modelius. Gaukite ekspertų lygio įžvalgas apie naudotojo sąsajos kokybę, aiškumą, estetiką ir prieinamumą – akimirksniu.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("Prisijungti   →", type="primary", use_container_width=True, key="hero_login_btn"):
            st.session_state['show_login_form'] = True
            st.rerun()
    
    st.divider()
    
    st.markdown("""
    <div style='text-align: center; margin: 3rem 0 2rem 0;'>
        <h2 style='color: #ffffff; font-size: 2rem; font-weight: 600;'>Kaip veikia sistema</h2>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div style='text-align: center; padding: 2rem 1rem; background: rgba(30, 41, 59, 0.6); border-radius: 16px; border: 2px solid rgba(148, 163, 184, 0.3);'>
            <div style='background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%); color: white; width: 70px; height: 70px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 2rem; font-weight: bold; margin: 0 auto 1.5rem auto; box-shadow: 0 4px 12px rgba(99, 102, 241, 0.4);'>1</div>
            <h3 style='color: #ffffff; font-size: 1.3rem; margin-bottom: 1rem; font-weight: 600;'>Įkėlimas</h3>
            <p style='color: #cbd5e1; font-size: 1rem; line-height: 1.6;'>
                Įkelkite mobiliosios aplikacijos ekrano nuotrauką
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style='text-align: center; padding: 2rem 1rem; background: rgba(30, 41, 59, 0.6); border-radius: 16px; border: 2px solid rgba(148, 163, 184, 0.3);'>
            <div style='background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%); color: white; width: 70px; height: 70px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 2rem; font-weight: bold; margin: 0 auto 1.5rem auto; box-shadow: 0 4px 12px rgba(99, 102, 241, 0.4);'>2</div>
            <h3 style='color: #ffffff; font-size: 1.3rem; margin-bottom: 1rem; font-weight: 600;'>Analizė</h3>
            <p style='color: #cbd5e1; font-size: 1rem; line-height: 1.6;'>
                DI analizuoja ir įvertina UI elementus pagal UX/UI kriterijus
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div style='text-align: center; padding: 2rem 1rem; background: rgba(30, 41, 59, 0.6); border-radius: 16px; border: 2px solid rgba(148, 163, 184, 0.3);'>
            <div style='background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%); color: white; width: 70px; height: 70px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 2rem; font-weight: bold; margin: 0 auto 1.5rem auto; box-shadow: 0 4px 12px rgba(99, 102, 241, 0.4);'>3</div>
            <h3 style='color: #ffffff; font-size: 1.3rem; margin-bottom: 1rem; font-weight: 600;'>Rezultatai</h3>
            <p style='color: #cbd5e1; font-size: 1rem; line-height: 1.6;'>
                Gaukite struktūruotą ataskaitą su rekomendacijomis
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    st.divider()
    
    st.markdown("""
    <div style='margin: 3rem 0;'>
        <h2 style='color: #ffffff; font-size: 2rem; margin-bottom: 2rem; text-align: center; font-weight: 600;'>
            Pagrindiniai Vertinimo Kriterijai
        </h2>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2, gap="large")
    
    with col1:
        st.markdown("""
        <div style='background: rgba(30, 41, 59, 0.8); border-radius: 12px; padding: 2rem; margin-bottom: 1.5rem; border: 2px solid rgba(148, 163, 184, 0.3); min-height: 180px;'>
            <h3 style='color: #60a5fa; font-size: 1.3rem; margin-bottom: 1rem; font-weight: 600;'>Vizualinė Hierarchija</h3>
            <p style='color: #cbd5e1; line-height: 1.7; font-size: 1rem;'>
                Aiškus elementų išdėstymas leidžia naudotojui greitai suprasti, kas svarbiausia ekrane.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div style='background: rgba(30, 41, 59, 0.8); border-radius: 12px; padding: 2rem; margin-bottom: 1.5rem; border: 2px solid rgba(148, 163, 184, 0.3); min-height: 180px;'>
            <h3 style='color: #a78bfa; font-size: 1.3rem; margin-bottom: 1rem; font-weight: 600;'>Tipografija</h3>
            <p style='color: #cbd5e1; line-height: 1.7; font-size: 1rem;'>
                Vertinamas šriftų pasirinkimas, jų nuoseklumas, skaitomumas ir hierarchija.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div style='background: rgba(30, 41, 59, 0.8); border-radius: 12px; padding: 2rem; margin-bottom: 1.5rem; border: 2px solid rgba(148, 163, 184, 0.3); min-height: 180px;'>
            <h3 style='color: #ef4444; font-size: 1.3rem; margin-bottom: 1rem; font-weight: 600;'>Navigacija</h3>
            <p style='color: #cbd5e1; line-height: 1.7; font-size: 1rem;'>
                Vertinama, ar naudotojas intuityviai supranta navigaciją aplikacijoje.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div style='background: rgba(30, 41, 59, 0.8); border-radius: 12px; padding: 2rem; margin-bottom: 1.5rem; border: 2px solid rgba(148, 163, 184, 0.3); min-height: 180px;'>
            <h3 style='color: #ec4899; font-size: 1.3rem; margin-bottom: 1rem; font-weight: 600;'>Patogumo Zona</h3>
            <p style='color: #cbd5e1; line-height: 1.7; font-size: 1rem;'>
                Įvertinama, ar svarbiausi veiksmai pasiekiami viena ranka (angl. thumb zone).
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style='background: rgba(30, 41, 59, 0.8); border-radius: 12px; padding: 2rem; margin-bottom: 1.5rem; border: 2px solid rgba(148, 163, 184, 0.3); min-height: 180px;'>
            <h3 style='color: #10b981; font-size: 1.3rem; margin-bottom: 1rem; font-weight: 600;'>Spalvų Kontrastas</h3>
            <p style='color: #cbd5e1; line-height: 1.7; font-size: 1rem;'>
                Analizuojama, ar tekstas pakankamai kontrastuoja su fonu.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div style='background: rgba(30, 41, 59, 0.8); border-radius: 12px; padding: 2rem; margin-bottom: 1.5rem; border: 2px solid rgba(148, 163, 184, 0.3); min-height: 180px;'>
            <h3 style='color: #f59e0b; font-size: 1.3rem; margin-bottom: 1rem; font-weight: 600;'>Mygtukai ir CTA</h3>
            <p style='color: #cbd5e1; line-height: 1.7; font-size: 1rem;'>
                Analizuojamas mygtukų dydis, pasiekiamumas ir vizualinis išskirtinumas.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div style='background: rgba(30, 41, 59, 0.8); border-radius: 12px; padding: 2rem; margin-bottom: 1.5rem; border: 2px solid rgba(148, 163, 184, 0.3); min-height: 180px;'>
            <h3 style='color: #06b6d4; font-size: 1.3rem; margin-bottom: 1rem; font-weight: 600;'>Proporcijos ir Erdvė</h3>
            <p style='color: #cbd5e1; line-height: 1.7; font-size: 1rem;'>
                Analizuojama baltoji erdvė, elementų tankis ir vizualinis „kvėpavimas".
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div style='background: rgba(30, 41, 59, 0.8); border-radius: 12px; padding: 2rem; margin-bottom: 1.5rem; border: 2px solid rgba(148, 163, 184, 0.3); min-height: 180px;'>
            <h3 style='color: #8b5cf6; font-size: 1.3rem; margin-bottom: 1rem; font-weight: 600;'>Konsistencija</h3>
            <p style='color: #cbd5e1; line-height: 1.7; font-size: 1rem;'>
                Vertinamas dizaino elementų nuoseklumas visoje aplikacijoje.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    st.divider()
    
    st.markdown("""
    <div style='background: rgba(30, 41, 59, 0.8); border-radius: 16px; padding: 2.5rem; margin: 2rem 0; border: 2px solid rgba(148, 163, 184, 0.3);'>
        <h2 style='color: #ffffff; font-size: 1.8rem; margin-bottom: 2rem; text-align: center; font-weight: 600;'>Kam Skirta Ši Sistema?</h2>
        <div style='display: grid; grid-template-columns: repeat(4, 1fr); gap: 2rem; margin-top: 2rem;'>
            <div style='text-align: center; padding: 1.5rem; background: rgba(20, 30, 48, 0.6); border-radius: 12px; border: 1px solid rgba(148, 163, 184, 0.2);'>
                <h4 style='color: #60a5fa; font-size: 1.2rem; margin-bottom: 0.75rem; font-weight: 600;'>UX/UI Dizaineriams</h4>
                <p style='color: #cbd5e1; font-size: 1rem; line-height: 1.6;'>Greitam pirminiam dizaino auditui</p>
            </div>
            <div style='text-align: center; padding: 1.5rem; background: rgba(20, 30, 48, 0.6); border-radius: 12px; border: 1px solid rgba(148, 163, 184, 0.2);'>
                <h4 style='color: #10b981; font-size: 1.2rem; margin-bottom: 0.75rem; font-weight: 600;'>Studentams</h4>
                <p style='color: #cbd5e1; font-size: 1rem; line-height: 1.6;'>Akademiniams tyrimams ir projektams</p>
            </div>
            <div style='text-align: center; padding: 1.5rem; background: rgba(20, 30, 48, 0.6); border-radius: 12px; border: 1px solid rgba(148, 163, 184, 0.2);'>
                <h4 style='color: #a78bfa; font-size: 1.2rem; margin-bottom: 0.75rem; font-weight: 600;'>Produktų Kūrėjams</h4>
                <p style='color: #cbd5e1; font-size: 1rem; line-height: 1.6;'>Sprendimų validavimui prieš testavimą</p>
            </div>
            <div style='text-align: center; padding: 1.5rem; background: rgba(20, 30, 48, 0.6); border-radius: 12px; border: 1px solid rgba(148, 163, 184, 0.2);'>
                <h4 style='color: #f59e0b; font-size: 1.2rem; margin-bottom: 0.75rem; font-weight: 600;'>Tyrėjams</h4>
                <p style='color: #cbd5e1; font-size: 1rem; line-height: 1.6;'>DI ir žmogaus vertinimų palyginimui</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_home_page():
    
    st.markdown("""
    <div style='background: rgba(30, 41, 59, 0.8); border-radius: 16px; padding: 2.5rem; margin: 2rem 0; border: 2px solid rgba(148, 163, 184, 0.3);'>
        <h2 style='color: #ffffff; font-size: 1.8rem; margin-bottom: 1.5rem; font-weight: 600;'>Apie Sistemą</h2>
        <p style='color: #e2e8f0; font-size: 1.05rem; line-height: 1.8; margin-bottom: 1rem;'>
            Ši platforma sukurta <strong>automatizuotam mobiliosios aplikacijos UX/UI dizaino vertinimui</strong>, 
            pasitelkiant didžiuosius kalbinius modelius (LLM), tokius kaip ChatGPT, Gemini ir Claude. 
            Sistema analizuoja pateiktą dizaino vaizdą arba aprašymą ir generuoja struktūruotą vertinimą pagal 
            pripažintas UX/UI gerąsias praktikas.
        </p>
        <p style='color: #e2e8f0; font-size: 1.05rem; line-height: 1.8;'>
            <strong>Pagrindinis tikslas</strong> – papildyti žmogaus ekspertinį vertinimą, pagreitinti dizaino 
            analizės procesą ir suteikti objektyvias, aiškiai struktūruotas įžvalgas ankstyvuose dizaino kūrimo etapuose.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div style='background: rgba(30, 41, 59, 0.8); border-radius: 16px; padding: 2.5rem; margin: 2rem 0; border: 2px solid rgba(148, 163, 184, 0.3);'>
        <h2 style='color: #ffffff; font-size: 1.8rem; margin-bottom: 1.5rem; font-weight: 600;'>Kas yra gerosios UX/UI dizaino praktikos?</h2>
        <p style='color: #e2e8f0; font-size: 1.05rem; line-height: 1.8;'>
            Gerosios UX/UI praktikos – tai <strong>moksliniais tyrimais ir praktiniais testavimais pagrįsti principai</strong>, 
            kurie padeda kurti patogias, aiškias ir estetiškai patrauklias mobilias aplikacijas. Šioje sistemoje dizainas 
            vertinamas pagal svarbiausius kriterijus, darančius tiesioginę įtaką naudotojo patirčiai.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div style='margin: 3rem 0;'>
        <h2 style='color: #ffffff; font-size: 2rem; margin-bottom: 2rem; text-align: center; font-weight: 600;'>
            Pagrindiniai Vertinimo Kriterijai
        </h2>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2, gap="large")
    
    with col1:
        st.markdown("""
        <div style='background: rgba(30, 41, 59, 0.8); border-radius: 12px; padding: 2rem; margin-bottom: 1.5rem; border: 2px solid rgba(148, 163, 184, 0.3); min-height: 180px;'>
            <h3 style='color: #60a5fa; font-size: 1.3rem; margin-bottom: 1rem; font-weight: 600;'>Vizualinė Hierarchija</h3>
            <p style='color: #cbd5e1; line-height: 1.7; font-size: 1rem;'>
                Aiškus elementų išdėstymas leidžia naudotojui greitai suprasti, kas svarbiausia ekrane. 
                Vertinama informacijos struktūra, dydžių kontrastai ir dėmesio fokusavimo sprendimai.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div style='background: rgba(30, 41, 59, 0.8); border-radius: 12px; padding: 2rem; margin-bottom: 1.5rem; border: 2px solid rgba(148, 163, 184, 0.3); min-height: 180px;'>
            <h3 style='color: #a78bfa; font-size: 1.3rem; margin-bottom: 1rem; font-weight: 600;'>Tipografija</h3>
            <p style='color: #cbd5e1; line-height: 1.7; font-size: 1rem;'>
                Vertinamas šriftų pasirinkimas, jų nuoseklumas, skaitomumas ir hierarchija 
                skirtinguose ekrano elementuose. Analizuojami šriftų dydžiai ir svoriai.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div style='background: rgba(30, 41, 59, 0.8); border-radius: 12px; padding: 2rem; margin-bottom: 1.5rem; border: 2px solid rgba(148, 163, 184, 0.3); min-height: 180px;'>
            <h3 style='color: #ef4444; font-size: 1.3rem; margin-bottom: 1rem; font-weight: 600;'>Navigacija</h3>
            <p style='color: #cbd5e1; line-height: 1.7; font-size: 1rem;'>
                Vertinama, ar naudotojas intuityviai supranta, kur jis yra aplikacijoje, 
                kaip grįžti atgal ir kaip pasiekti pagrindines funkcijas. Informacijos architektūra turi būti aiški.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div style='background: rgba(30, 41, 59, 0.8); border-radius: 12px; padding: 2rem; margin-bottom: 1.5rem; border: 2px solid rgba(148, 163, 184, 0.3); min-height: 180px;'>
            <h3 style='color: #ec4899; font-size: 1.3rem; margin-bottom: 1rem; font-weight: 600;'>Patogumo Zona</h3>
            <p style='color: #cbd5e1; line-height: 1.7; font-size: 1rem;'>
                Įvertinama, ar svarbiausi veiksmai pasiekiami viena ranka (angl. thumb zone), 
                atsižvelgiant į mobiliųjų įrenginių naudojimo įpročius.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style='background: rgba(30, 41, 59, 0.8); border-radius: 12px; padding: 2rem; margin-bottom: 1.5rem; border: 2px solid rgba(148, 163, 184, 0.3); min-height: 180px;'>
            <h3 style='color: #10b981; font-size: 1.3rem; margin-bottom: 1rem; font-weight: 600;'>Spalvų Kontrastas ir Prieinamumas</h3>
            <p style='color: #cbd5e1; line-height: 1.7; font-size: 1rem;'>
                Analizuojama, ar tekstas ir interaktyvūs elementai pakankamai kontrastuoja su fonu, 
                ar dizainas atitinka prieinamumo rekomendacijas skirtingiems naudotojams.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div style='background: rgba(30, 41, 59, 0.8); border-radius: 12px; padding: 2rem; margin-bottom: 1.5rem; border: 2px solid rgba(148, 163, 184, 0.3); min-height: 180px;'>
            <h3 style='color: #f59e0b; font-size: 1.3rem; margin-bottom: 1rem; font-weight: 600;'>Mygtukai ir CTA</h3>
            <p style='color: #cbd5e1; line-height: 1.7; font-size: 1rem;'>
                Analizuojamas mygtukų dydis, pasiekiamumas nykščio zonoje, vizualinis išskirtinumas 
                bei veiksmų aiškumas. Call-to-Action elementai turi būti lengvai identifikuojami.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div style='background: rgba(30, 41, 59, 0.8); border-radius: 12px; padding: 2rem; margin-bottom: 1.5rem; border: 2px solid rgba(148, 163, 184, 0.3); min-height: 180px;'>
            <h3 style='color: #06b6d4; font-size: 1.3rem; margin-bottom: 1rem; font-weight: 600;'>Proporcijos ir Erdvė</h3>
            <p style='color: #cbd5e1; line-height: 1.7; font-size: 1rem;'>
                Analizuojama baltoji erdvė, elementų tankis, vizualinis „kvėpavimas" ir ekranų neperkrautumas. 
                Tinkamas erdvės naudojimas pagerina skaitomumą.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div style='background: rgba(30, 41, 59, 0.8); border-radius: 12px; padding: 2rem; margin-bottom: 1.5rem; border: 2px solid rgba(148, 163, 184, 0.3); min-height: 180px;'>
            <h3 style='color: #8b5cf6; font-size: 1.3rem; margin-bottom: 1rem; font-weight: 600;'>Konsistencija</h3>
            <p style='color: #cbd5e1; line-height: 1.7; font-size: 1rem;'>
                Vertinamas dizaino elementų nuoseklumas visoje aplikacijoje. 
                Panašūs veiksmai turėtų būti atpažįstami ir vykdomi panašiai.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("""
    <div style='background: rgba(30, 41, 59, 0.8); border-radius: 16px; padding: 2.5rem; margin: 2rem 0; border: 2px solid rgba(148, 163, 184, 0.3);'>
        <h2 style='color: #ffffff; font-size: 1.8rem; margin-bottom: 2rem; font-weight: 600;'>Kaip Veikia DI Vertinimas?</h2>
        <div style='display: grid; grid-template-columns: repeat(4, 1fr); gap: 1.5rem; margin-top: 2rem;'>
            <div style='text-align: center; padding: 1.5rem; background: rgba(20, 30, 48, 0.6); border-radius: 12px; border: 1px solid rgba(148, 163, 184, 0.2);'>
                <div style='background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%); color: white; width: 60px; height: 60px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 1.5rem; font-weight: bold; margin: 0 auto 1rem auto;'>1</div>
                <h4 style='color: #ffffff; font-size: 1.1rem; margin-bottom: 0.5rem; font-weight: 600;'>Įkėlimas</h4>
                <p style='color: #cbd5e1; font-size: 0.95rem; line-height: 1.5;'>Naudotojas įkelia ekrano nuotrauką</p>
            </div>
            <div style='text-align: center; padding: 1.5rem; background: rgba(20, 30, 48, 0.6); border-radius: 12px; border: 1px solid rgba(148, 163, 184, 0.2);'>
                <div style='background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%); color: white; width: 60px; height: 60px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 1.5rem; font-weight: bold; margin: 0 auto 1rem auto;'>2</div>
                <h4 style='color: #ffffff; font-size: 1.1rem; margin-bottom: 0.5rem; font-weight: 600;'>Analizė</h4>
                <p style='color: #cbd5e1; font-size: 0.95rem; line-height: 1.5;'>Sistema generuoja standartizuotą užklausą</p>
            </div>
            <div style='text-align: center; padding: 1.5rem; background: rgba(20, 30, 48, 0.6); border-radius: 12px; border: 1px solid rgba(148, 163, 184, 0.2);'>
                <div style='background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%); color: white; width: 60px; height: 60px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 1.5rem; font-weight: bold; margin: 0 auto 1rem auto;'>3</div>
                <h4 style='color: #ffffff; font-size: 1.1rem; margin-bottom: 0.5rem; font-weight: 600;'>Vertinimas</h4>
                <p style='color: #cbd5e1; font-size: 0.95rem; line-height: 1.5;'>DI vertina pagal 8 kriterijus</p>
            </div>
            <div style='text-align: center; padding: 1.5rem; background: rgba(20, 30, 48, 0.6); border-radius: 12px; border: 1px solid rgba(148, 163, 184, 0.2);'>
                <div style='background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%); color: white; width: 60px; height: 60px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 1.5rem; font-weight: bold; margin: 0 auto 1rem auto;'>4</div>
                <h4 style='color: #ffffff; font-size: 1.1rem; margin-bottom: 0.5rem; font-weight: 600;'>Rezultatai</h4>
                <p style='color: #cbd5e1; font-size: 0.95rem; line-height: 1.5;'>Pateikiama struktūruota ataskaita</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div style='background: rgba(30, 41, 59, 0.8); border-radius: 16px; padding: 2.5rem; margin: 2rem 0; border: 2px solid rgba(148, 163, 184, 0.3);'>
        <h2 style='color: #ffffff; font-size: 1.8rem; margin-bottom: 2rem; text-align: center; font-weight: 600;'>Kam Skirta Ši Sistema?</h2>
        <div style='display: grid; grid-template-columns: repeat(4, 1fr); gap: 2rem; margin-top: 2rem;'>
            <div style='text-align: center; padding: 1.5rem; background: rgba(20, 30, 48, 0.6); border-radius: 12px; border: 1px solid rgba(148, 163, 184, 0.2);'>
                <h4 style='color: #60a5fa; font-size: 1.2rem; margin-bottom: 0.75rem; font-weight: 600;'>UX/UI Dizaineriams</h4>
                <p style='color: #cbd5e1; font-size: 1rem; line-height: 1.6;'>Greitam pirminiam dizaino auditui</p>
            </div>
            <div style='text-align: center; padding: 1.5rem; background: rgba(20, 30, 48, 0.6); border-radius: 12px; border: 1px solid rgba(148, 163, 184, 0.2);'>
                <h4 style='color: #10b981; font-size: 1.2rem; margin-bottom: 0.75rem; font-weight: 600;'>Studentams</h4>
                <p style='color: #cbd5e1; font-size: 1rem; line-height: 1.6;'>Akademiniams tyrimams ir projektams</p>
            </div>
            <div style='text-align: center; padding: 1.5rem; background: rgba(20, 30, 48, 0.6); border-radius: 12px; border: 1px solid rgba(148, 163, 184, 0.2);'>
                <h4 style='color: #a78bfa; font-size: 1.2rem; margin-bottom: 0.75rem; font-weight: 600;'>Produktų Kūrėjams</h4>
                <p style='color: #cbd5e1; font-size: 1rem; line-height: 1.6;'>Sprendimų patvirtinimas prieš testavimą</p>
            </div>
            <div style='text-align: center; padding: 1.5rem; background: rgba(20, 30, 48, 0.6); border-radius: 12px; border: 1px solid rgba(148, 163, 184, 0.2);'>
                <h4 style='color: #f59e0b; font-size: 1.2rem; margin-bottom: 0.75rem; font-weight: 600;'>Tyrėjams</h4>
                <p style='color: #cbd5e1; font-size: 1rem; line-height: 1.6;'>DI ir žmogaus vertinimų palyginimui</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    return "" 