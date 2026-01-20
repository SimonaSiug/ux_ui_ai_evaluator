"""
Nuotraukų patikrinimas - tikrina ar tai mobiliosios aplikacijos UI
"""
import base64
from PIL import Image
from io import BytesIO


def validate_image_basic(image_bytes):
    try:

        if len(image_bytes) > 10 * 1024 * 1024:  # dydžio tikrinimas
            return False, "Nuotrauka per didelė. Maksimalus dydis: 10MB"
        
        img = Image.open(BytesIO(image_bytes))
        
        width, height = img.size
        aspect_ratio = height / width if width > 0 else 0
        
        if not (1.3 <= aspect_ratio <= 2.5 or 0.4 <= aspect_ratio <= 0.8):
            return True, f"Nuotrauka įkelta (proporcijos: {aspect_ratio:.2f})"
        
        return True, "Nuotrauka tinkamo formato"
    
    except Exception as e:
        return False, f"Klaida tikrinant nuotrauką: {str(e)}"


def validate_image_with_ai(image_bytes, image_mime_type):
    try:
        from config import IMAGE_VALIDATION_PROMPT, GEMINI_API_KEY, CLAUDE_API_KEY, OPENAI_API_KEY
    except ImportError:
        return True, "Patikrinimas praleistas (konfigūracija nerasta)"
    
    image_base64 = base64.b64encode(image_bytes).decode('utf-8')
    
    if GEMINI_API_KEY:
        result = _validate_with_gemini(image_base64, image_mime_type)
        if result is not None:
            return result
    
    if CLAUDE_API_KEY:
        result = _validate_with_claude(image_base64, image_mime_type)
        if result is not None:
            return result
    
    if OPENAI_API_KEY:
        result = _validate_with_openai(image_base64, image_mime_type)
        if result is not None:
            return result
    
    return True, "AI validacija praleista (nėra API raktų)"


def should_skip_validation():
    try:
        from config import GEMINI_API_KEY, CLAUDE_API_KEY, OPENAI_API_KEY
        return not (GEMINI_API_KEY or CLAUDE_API_KEY or OPENAI_API_KEY)
    except:
        return True


def _validate_with_gemini(image_base64, image_mime_type):
    try:
        import google.generativeai as genai
        from config import GEMINI_API_KEY, IMAGE_VALIDATION_PROMPT
        
        genai.configure(api_key=GEMINI_API_KEY)
        model = genai.GenerativeModel('gemini-2.0-flash-exp')
        
        response = model.generate_content([
            IMAGE_VALIDATION_PROMPT,
            {
                'mime_type': image_mime_type,
                'data': image_base64
            }
        ])
        
        answer = response.text.strip().upper()
        
        if "TAIP" in answer or "YES" in answer or "TRUE" in answer:
            return True, "Patvirtinta: Mobiliosios aplikacijos UI dizainas"
        elif "NE" in answer or "NO" in answer or "FALSE" in answer:
            return False, "Ši nuotrauka nėra mobiliosios aplikacijos UI dizainas"
        else:
            return True, "Nuotrauka įkelta (validacija neaiški)"
    
    except Exception as e:
        print(f"Gemini validacijos klaida: {e}")
        return None


def _validate_with_claude(image_base64, image_mime_type):
    """Validuoti su Claude"""
    try:
        import anthropic
        from config import CLAUDE_API_KEY, IMAGE_VALIDATION_PROMPT
        
        client = anthropic.Anthropic(api_key=CLAUDE_API_KEY)
        
        response = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=10,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image",
                            "source": {
                                "type": "base64",
                                "media_type": image_mime_type,
                                "data": image_base64,
                            },
                        },
                        {
                            "type": "text",
                            "text": IMAGE_VALIDATION_PROMPT
                        }
                    ],
                }
            ],
        )
        
        answer = response.content[0].text.strip().upper()
        
        if "TAIP" in answer or "YES" in answer or "TRUE" in answer:
            return True, "Patvirtinta: Mobiliosios aplikacijos UI dizainas"
        elif "NE" in answer or "NO" in answer or "FALSE" in answer:
            return False, "Ši nuotrauka nėra mobiliosios aplikacijos UI dizainas"
        else:
            return True, "Nuotrauka įkelta (validacija neaiški)"
    
    except Exception as e:
        print(f"Claude validacijos klaida: {e}")
        return None


def _validate_with_openai(image_base64, image_mime_type):
    try:
        from openai import OpenAI
        from config import OPENAI_API_KEY, IMAGE_VALIDATION_PROMPT
        
        client = OpenAI(api_key=OPENAI_API_KEY)
        
        response = client.chat.completions.create(
            model="gpt-4o",
            max_tokens=10,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:{image_mime_type};base64,{image_base64}"
                            }
                        },
                        {
                            "type": "text",
                            "text": IMAGE_VALIDATION_PROMPT
                        }
                    ]
                }
            ]
        )
        
        answer = response.choices[0].message.content.strip().upper()
        
        if "TAIP" in answer or "YES" in answer or "TRUE" in answer:
            return True, "Patvirtinta: Mobiliosios aplikacijos UI dizainas"
        elif "NE" in answer or "NO" in answer or "FALSE" in answer:
            return False, "Ši nuotrauka nėra mobiliosios aplikacijos UI dizainas"
        else:
            return True, "Nuotrauka įkelta (validacija neaiški)"
    
    except Exception as e:
        print(f"OpenAI validacijos klaida: {e}")
        return None