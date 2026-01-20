"""
Konfigūracijos failas
"""
import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
CLAUDE_API_KEY = os.getenv("CLAUDE_API_KEY")

IMAGE_VALIDATION_PROMPT = """Analizuok šią nuotrauką ir atsakyk TIK vienu žodžiu: TAIP arba NE.

Ar ši nuotrauka yra mobiliosios aplikacijos UI dizainas arba mobiliosios aplikacijos UI elementas?

Mobiliosios aplikacijos UI apima:
- Mobiliosios aplikacijos ekranai (iOS, Android)
- Mobiliosios aplikacijos komponentai (mygtukai, formos, navigacija)
- Mobiliosios aplikacijos prototipai
- UI mockups skirta mobiliems įrenginiams
- Mobiliųjų aplikacijų dizaino koncepcijos

TAI NĖRA mobiliosios aplikacijos UI:
- Kompiuterio/desktop aplikacijų dizainai
- Svetainių dizainai
- Grafikos dizainas
- Nuotraukos iš realaus pasaulio
- Asmeninės nuotraukos
- Objektų nuotraukos
- Gamtos vaizdai
- Abstraktus menas

Atsakyk TIKSLIAI:
- Jei TAI YRA mobiliosios aplikacijos UI: atsakyk "TAIP"
- Jei TAI NĖRA mobiliosios aplikacijos UI: atsakyk "NE"

Tavo atsakymas (TIK vienas žodis):"""

DEFAULT_PROMPT = """Įvertink šį mobiliosios aplikacijos UI dizainą pagal UX/UI geriausią praktiką.

Pateik atsakymą TIKSLIAI šiuo formatu:

**Bendras įvertinimas: X/10**

**Kriterijai:**
- Vizualinė hierarchija: X/10
- Prieinamumas: X/10
- Konsistencija: X/10
- Patogumo zona: X/10
- CTA aiškumas: X/10
- Turinys ir erdvė: X/10
- Navigacija: X/10
- Atsako greitis: X/10

**Stiprybės:**
- Konkretus dizaino elementas, kuris gerai veikia
- Kitas teigiamas aspektas
- Dar vienas stiprus dizaino sprendimas

**Trūkumai:**
- Konkretus dizaino elementas, kurį reikėtų patobulinti
- Kita problema ar silpna vieta
- Dar vienas tobulintinas aspektas

**Rekomendacijos:**
- Praktinis patarimas dizaino gerinimui
- Kitas patobulinimo pasiūlymas
- Dar viena rekomendacija"""

MODEL_NAMES = {
    'gemini': 'Gemini 2.0 Flash',
    'claude': 'Claude Sonnet 4',
    'openai': 'GPT-4o'
}

PAGE_CONFIG = {
    'page_title': 'DI Dizaino Vertintojas',
    'layout': 'wide',
    'initial_sidebar_state': 'expanded'
}