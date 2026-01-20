import google.generativeai as genai
import base64
from openai import OpenAI
from config import OPENAI_API_KEY, GEMINI_API_KEY, CLAUDE_API_KEY, MODEL_NAMES
from utils import encode_image_base64, extract_score

try:
    import anthropic
    claude_client = anthropic.Anthropic(api_key=CLAUDE_API_KEY) if CLAUDE_API_KEY else None
except Exception as e:
    print(f"Claude kliento inicijavimas nepavyko: {e}")
    claude_client = None

try:
    openai_client = OpenAI(api_key=OPENAI_API_KEY) if OPENAI_API_KEY else None
except Exception as e:
    print(f"OpenAI kliento inicijavimas nepavyko: {e}")
    openai_client = None

try:
    if GEMINI_API_KEY:
        genai.configure(api_key=GEMINI_API_KEY)
        gemini_available = True
        print("Gemini API sukonfigūruotas sėkmingai")
    else:
        gemini_available = False
        print("Gemini API raktas nerastas")
except Exception as e:
    print(f"Gemini kliento inicijavimas nepavyko: {e}")
    gemini_available = False


def evaluate_with_gemini(image_bytes, mime_type, prompt):
    if not gemini_available:
        return None
    
    try:
        base64_image = base64.b64encode(image_bytes).decode('utf-8')
        
        model = genai.GenerativeModel('gemini-2.0-flash-exp')
        
        response = model.generate_content([
            prompt,
            {
                'mime_type': mime_type,
                'data': base64_image
            }
        ])
        
        return response.text
    except Exception as e:
        print(f"Gemini klaida: {e}")
        return None


def evaluate_with_claude(image_bytes, mime_type, prompt):
    if not claude_client:
        return None
    
    try:
        base64_image = encode_image_base64(image_bytes)
        message = claude_client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=2000,
            messages=[{
                "role": "user",
                "content": [
                    {
                        "type": "image",
                        "source": {
                            "type": "base64",
                            "media_type": mime_type,
                            "data": base64_image
                        }
                    },
                    {
                        "type": "text",
                        "text": prompt
                    }
                ]
            }]
        )
        return message.content[0].text
    except Exception as e:
        print(f"Claude klaida: {e}")
        return None


def evaluate_with_openai(image_bytes, mime_type, prompt):
    if not openai_client:
        return None
    
    try:
        base64_image = encode_image_base64(image_bytes)
        response = openai_client.chat.completions.create(
            model="gpt-4o",
            messages=[{
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": prompt
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:{mime_type};base64,{base64_image}"
                        }
                    }
                ]
            }],
            temperature=0.0,
            max_tokens=2000
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"OpenAI klaida: {e}")
        return None


def auto_evaluate(image_bytes, mime_type, prompt):
    results = {}
    
    if openai_client:
        result = evaluate_with_openai(image_bytes, mime_type, prompt)
        if result:
            results[MODEL_NAMES['openai']] = result
    
    if claude_client:
        result = evaluate_with_claude(image_bytes, mime_type, prompt)
        if result:
            results[MODEL_NAMES['claude']] = result
    
    if gemini_available:
        result = evaluate_with_gemini(image_bytes, mime_type, prompt)
        if result:
            results[MODEL_NAMES['gemini']] = result
    
    if not results:
        return None, None, {}
    
    best_model = None
    best_score = -1
    best_result = None
    
    for model, result in results.items():
        score = extract_score(result)
        if score is not None:
            if score > best_score or best_score == -1:
                best_score = score
                best_model = model
                best_result = result
        elif best_result is None:
            best_model = model
            best_result = result
    
    return best_result, best_model, results


def get_available_models():
    models = ["Automatinis (Rekomenduojamas)"]
    
    if openai_client:
        models.append(f"🟢 {MODEL_NAMES['openai']}")
    if claude_client:
        models.append(f"🟣 {MODEL_NAMES['claude']}")
    if gemini_available:
        models.append(f"🔷 {MODEL_NAMES['gemini']}")
    
    return models