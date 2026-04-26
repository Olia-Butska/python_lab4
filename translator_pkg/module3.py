from deep_translator import GoogleTranslator
from langdetect import detect, detect_langs

def TransLate(text, scr, dest):
    try:
        # scr='auto' в deep_translator працює через source='auto'
        return GoogleTranslator(source=scr, target=dest).translate(text)
    except Exception as e: return str(e)

def LangDetect(text, set="all"):
    try:
        if set == "lang": return detect(text)
        res = detect_langs(text)[0]
        if set == "confidence": return res.prob
        return f"{res.lang}, {res.prob}"
    except Exception as e: return str(e)

def CodeLang(lang):
    # deep_translator має свій список мов
    langs_dict = GoogleTranslator().get_supported_languages(as_dict=True)
    if lang.lower() in langs_dict: return langs_dict[lang.lower()]
    for name, code in langs_dict.items():
        if code == lang.lower(): return name.capitalize()
    return "Error"