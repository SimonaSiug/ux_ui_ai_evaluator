"""
Pagalbinės funkcijos
"""
import base64
import re


def encode_image_base64(image_bytes):
    return base64.b64encode(image_bytes).decode('utf-8')


def extract_score(text):
    match = re.search(r'Bendras įvertinimas:\s*(\d+(?:\.\d+)?)/10', text)
    if match:
        return float(match.group(1))
    return None


def get_score_class(score):
    if score >= 8:
        return 'score-high'
    elif score >= 6:
        return 'score-medium'
    else:
        return 'score-low'


def format_model_name(selected_model):
    if "Gemini" in selected_model:
        return "Gemini 2.0 Flash"
    elif "Claude" in selected_model:
        return "Claude Sonnet 4"
    elif "GPT" in selected_model:
        return "GPT-4o"
    return None
