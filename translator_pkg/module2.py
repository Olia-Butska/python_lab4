

import sys
from googletrans import Translator, LANGUAGES

def _check_ver():
    if sys.version_info >= (3, 13):
        print("Warning: Current Python version is 3.13+. googletrans 3.1.0a0 may be unstable.")

def TransLate(text, scr, dest):
    _check_ver()
    try:
        t = Translator()
        return t.translate(text, src=scr, dest=dest).text
    except Exception as e: return str(e)

def LangDetect(text, set="all"):
    _check_ver()
    try:
        t = Translator()
        res = t.detect(text)
        if set == "lang": return res.lang
        if set == "confidence": return res.confidence
        return f"{res.lang}, {res.confidence}"
    except Exception as e: return str(e)

def CodeLang(lang):
    lang = lang.lower()
    if lang in LANGUAGES: return LANGUAGES[lang].capitalize()
    for c, n in LANGUAGES.items():
        if n.lower() == lang: return c
    return "Error"