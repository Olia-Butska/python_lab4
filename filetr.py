import json
import os
import re
import asyncio
from translator_pkg import module1 as tr # Використовуємо 1-й модуль

async def main():
    # Читання конфігурації
    if not os.path.exists("config.json"):
        print("Помилка: config.json не знайдено")
        return

    with open("config.json", "r") as f:
        conf = json.load(f)

    # I. Статистика файлу
    file_name = conf['input_file']
    if not os.path.exists(file_name):
        print(f"Файл {file_name} відсутній")
        return

    size = os.path.getsize(file_name)
    with open(file_name, 'r', encoding='utf-8') as f:
        content = f.read()

    sentences = re.split(r'(?<=[.!?]) +', content.strip())
    detected_lang = await tr.LangDetect(content, "lang")

    print(f"Назва файлу: {file_name}")
    print(f"Розмір: {size} байт")
    print(f"Символів: {len(content)}")
    print(f"Речень: {len(sentences)}")
    print(f"Мова: {detected_lang}")

    # II. Обмеження речень
    max_s = conf.get('max_sentences', 10)
    text_to_tr = " ".join(sentences[:max_s])

    # IV. Переклад
    translated = await tr.TransLate(text_to_tr, "auto", conf['target_lang'])

    # V. Вивід
    if conf['output'] == "screen":
        print(f"\nМова перекладу: {conf['target_lang']}")
        print(f"Модуль: module1")
        print(f"Результат:\n{translated}")
    else:
        out_name = f"{os.path.splitext(file_name)[0]}_{conf['target_lang']}.txt"
        with open(out_name, "w", encoding="utf-8") as f:
            f.write(translated)
        print("Ok")

if __name__ == "__main__":
    asyncio.run(main())