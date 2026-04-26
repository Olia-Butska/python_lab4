import asyncio
from googletrans import Translator, LANGUAGES

# Створюємо один спільний об'єкт для модуля
_translator = Translator()

async def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        # Запускаємо синхронний метод translate у окремому потоці для асинхронності
        res = await asyncio.to_thread(_translator.translate, text, src=scr, dest=dest)
        return res.text
    except Exception as e:
        return f"Error: {e}"

async def LangDetect(text: str, set: str = "all") -> str:
    try:
        # Запускаємо синхронний метод detect асинхронно
        res = await asyncio.to_thread(_translator.detect, text)
        if set == "lang": return res.lang
        if set == "confidence": return str(res.confidence)
        return f"{res.lang}, {res.confidence}"
    except Exception as e:
        return f"Error: {e}"

def CodeLang(lang: str) -> str:
    lang = lang.lower().strip()
    if lang in LANGUAGES: return LANGUAGES[lang].capitalize()
    for code, name in LANGUAGES.items():
        if name.lower() == lang: return code
    return "Error: Language not found"

async def LanguageList(out: str = "screen", text: str = None) -> str:
    try:
        header = f"{'N':<4} {'Language':<18} {'ISO-639':<10}"
        if text: header += f" {'Translation':<25}"
        output = [header, "-" * len(header)]
        
        for i, (code, name) in enumerate(LANGUAGES.items(), 1):
            row = f"{i:<4} {name.capitalize():<18} {code:<10}"
            if text:
                # Використовуємо асинхронний виклик нашої ж функції
                trans_text = await TransLate(text, "auto", code)
                row += f" {trans_text}"
            output.append(row)
        
        final_text = "\n".join(output)
        if out == "file":
            with open("lang_table.txt", "w", encoding="utf-8") as f:
                f.write(final_text)
        else:
            print(final_text)
        return "Ok"
    except Exception as e:
        return f"Error: {e}"
    