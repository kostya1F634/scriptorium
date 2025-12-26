#!/usr/bin/env python3
"""
Генератор каталога шрифтов Typst
Автоматически считывает все доступные шрифты и создает типографский каталог
"""

import subprocess
import sys
import argparse
from datetime import datetime

# Словари для интернационализации
UI_TEXT = {
    'ru': {
        'title': 'Каталог шрифтов Typst',
        'subtitle': 'Полный справочник всех доступных шрифтов',
        'auto_generated': 'Автоматически сгенерировано',
        'total_fonts': 'Всего шрифтов:',
        'description': 'Каждый шрифт представлен с образцами текста, демонстрацией различных стилей, размеров и математических символов.',
        'toc_title': 'Содержание',
        'samples_heading': 'Образцы шрифтов',
    },
    'en': {
        'title': 'Typst Fonts Catalog',
        'subtitle': 'Complete reference of all available fonts',
        'auto_generated': 'Automatically generated',
        'total_fonts': 'Total fonts:',
        'description': 'Each font is presented with text samples demonstrating various styles, sizes, and mathematical symbols.',
        'toc_title': 'Table of Contents',
        'samples_heading': 'Font Samples',
    }
}

TEST_TEXT = {
    'ru': {
        'pangram': 'Съешь ещё этих мягких французских булок, да выпей чаю.',
        'styles_label': 'Стили текста',
        'bold': 'Жирный текст',
        'italic': 'Курсив',
        'bold_italic': 'Жирный курсив',
        'underlined': 'Подчеркнутый',
        'strikethrough': 'Зачеркнутый',
        'sizes_label': 'Размеры',
        'small': 'Мелкий текст',
        'normal': 'Обычный текст',
        'large': 'Крупный текст',
        'heading': 'Заголовок',
        'practical': 'Цена товара: 1234.56 руб. (скидка 15%). Телефон: +7-900-123-45-67. Email: info\\@company.ru',
    },
    'en': {
        'pangram': 'The quick brown fox jumps over the lazy dog.',
        'styles_label': 'Text styles',
        'bold': 'Bold text',
        'italic': 'Italic text',
        'bold_italic': 'Bold Italic text',
        'underlined': 'Underlined text',
        'strikethrough': 'Strikethrough text',
        'sizes_label': 'Sizes',
        'small': 'Small text',
        'normal': 'Normal text',
        'large': 'Large text',
        'heading': 'Heading text',
        'practical': 'Product price: \\$1234.56 USD (15% discount). Phone: +1-800-123-4567. Contact: support\\@example.com',
    }
}


def get_typst_fonts():
    """Получает список всех доступных шрифтов Typst"""
    try:
        result = subprocess.run(['typst', 'fonts'], capture_output=True, text=True, check=True)
        fonts = [line.strip() for line in result.stdout.strip().split('\n') if line.strip()]
        return fonts
    except subprocess.CalledProcessError as e:
        print(f"Ошибка при получении списка шрифтов: {e}", file=sys.stderr)
        sys.exit(1)
    except FileNotFoundError:
        print("Ошибка: typst не найден. Установите Typst.", file=sys.stderr)
        sys.exit(1)


def generate_font_sample_function(test_langs):
    """Генерирует функцию font-sample с учетом выбранных языков тестирования"""

    sections = []

    # Базовый текст (панграммы)
    pangrams = []
    for lang in test_langs:
        pangrams.append(TEST_TEXT[lang]['pangram'])

    if pangrams:
        sections.append(f'''
    // Базовый текст
    #text(size: 11pt)[
      {' '.join(pangrams)}
    ]
    #line(length: 100%, stroke: 0.5pt + rgb("#ddd"))
    #v(0.3em)''')

    # Стили текста для каждого языка
    for lang in test_langs:
        t = TEST_TEXT[lang]
        label = f"// {t['styles_label']}" if lang == test_langs[0] else f"// {t['styles_label']} ({lang.upper()})"
        sections.append(f'''
    {label}
    #text(size: 10pt)[
      *{t['bold']}* | _{t['italic']}_ | *_{t['bold_italic']}_* | #underline[{t['underlined']}] | #strike[{t['strikethrough']}]
    ]''')

    sections.append('''
    #line(length: 100%, stroke: 0.5pt + rgb("#ddd"))
    #v(0.3em)''')

    # Размеры для каждого языка
    for lang in test_langs:
        t = TEST_TEXT[lang]
        label = f"// {t['sizes_label']}" if lang == test_langs[0] else f"// {t['sizes_label']} ({lang.upper()})"
        sections.append(f'''
    {label}
    #text(size: 8pt)[{t['small']} (8pt)] |
    {t['normal']} (10pt) |
    #text(size: 12pt)[{t['large']} (12pt)] |
    #text(size: 14pt)[{t['heading']} (14pt)]''')

    sections.append('''
    #line(length: 100%, stroke: 0.5pt + rgb("#ddd"))
    #v(0.3em)''')

    # Практические примеры для каждого языка
    sections.append('''
    // Практические примеры
    #text(size: 10pt)[''')
    for lang in test_langs:
        sections.append(f'''
      {TEST_TEXT[lang]['practical']}''')
    sections.append('''
    ]
    #line(length: 100%, stroke: 0.5pt + rgb("#ddd"))
    #v(0.3em)''')

    # Символы (одинаковые для всех языков)
    sections.append('''
    // Цифры и специальные символы
    #text(size: 9pt)[
      0123456789 | + - × ÷ = ≠ ≈ ± ∞ √ ∑ ∫ | % № ° § ¶ © ® ™ | α β γ δ ε π σ ω | « » " " ' '
    ]''')

    function_body = '\n'.join(sections)

    return f'''// Функция для отображения образца шрифта
#let font-sample(font-name) = {{
  block(
    width: 100%,
    fill: rgb("#f8f8f8"),
    inset: 12pt,
    radius: 5pt,
    breakable: false,
  )[
    #text(size: 15pt, weight: "bold", fill: rgb("#2c3e50"))[#font-name]

    #set text(font: font-name)

    #v(0.4em)
{function_body}
  ]
  v(0.8em)
}}
'''


def generate_typst_document(fonts, ui_lang='ru', test_langs=None):
    """Генерирует содержимое Typst документа"""

    if test_langs is None:
        test_langs = ['ru', 'en']

    ui = UI_TEXT[ui_lang]

    # Заголовок документа
    header = f'''#set page(margin: 1.5cm, numbering: "1")
#set text(size: 10pt, lang: "{ui_lang}")

// Убираем нумерацию у заголовков второго уровня (названия шрифтов)
#show heading.where(level: 2): it => {{
  block(above: 1.4em, below: 0.8em)[
    #text(size: 13pt, weight: "bold", fill: rgb("#444"))[#it.body]
  ]
}}

// Титульная страница
#page[
  #set align(center + horizon)

  #text(size: 24pt, weight: "bold")[
    {ui['title']}
  ]

  #v(2em)

  #text(size: 14pt)[
    {ui['subtitle']}
  ]

  #v(1em)

  #text(size: 12pt, fill: rgb("#666"))[
    {ui['auto_generated']}
  ]

  #v(0.5em)

  #text(size: 11pt, fill: rgb("#888"))[
    {datetime.now().strftime("%d.%m.%Y %H:%M")}
  ]

  #v(2em)

  #block(
    width: 80%,
    inset: 15pt,
    fill: rgb("#f0f0f0"),
    radius: 5pt
  )[
    #text(size: 10pt)[
      {ui['total_fonts']} *{len(fonts)}*

      #v(0.5em)

      {ui['description']}
    ]
  ]
]

// Содержание
#page[
  #outline(
    title: [{ui['toc_title']}],
    indent: auto,
  )
]

{generate_font_sample_function(test_langs)}

// Заголовок раздела с образцами
= {ui['samples_heading']}

'''

    # Генерация образцов для каждого шрифта
    font_samples = '\n'.join([f'== {font}\n#font-sample("{font}")\n' for font in fonts])

    return header + font_samples


def parse_args():
    """Парсит аргументы командной строки"""
    parser = argparse.ArgumentParser(
        description='Генератор каталога шрифтов Typst',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Примеры использования:
  %(prog)s                           # По умолчанию: русский UI, тесты на русском и английском
  %(prog)s --ui-lang en              # Английский интерфейс, тесты на обоих языках
  %(prog)s --test-langs ru           # Только русские тесты
  %(prog)s --test-langs en           # Только английские тесты
  %(prog)s --test-langs ru en        # Тесты на обоих языках (по умолчанию)
  %(prog)s --ui-lang en --test-langs en  # Полностью английский каталог
        '''
    )

    parser.add_argument(
        '--ui-lang',
        choices=['ru', 'en'],
        default='ru',
        help='Язык интерфейса каталога (заголовки, описания). По умолчанию: ru'
    )

    parser.add_argument(
        '--test-langs',
        nargs='+',
        choices=['ru', 'en'],
        default=['ru', 'en'],
        help='Языки для тестовых образцов. Можно указать несколько. По умолчанию: ru en'
    )

    parser.add_argument(
        '-o', '--output',
        default='fonts_check.typ',
        help='Имя выходного файла. По умолчанию: fonts_check.typ'
    )

    return parser.parse_args()


def main():
    import os

    args = parse_args()

    # Переходим в директорию скрипта
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)

    print("Получение списка шрифтов Typst...")
    fonts = get_typst_fonts()
    print(f"Найдено шрифтов: {len(fonts)}")

    print(f"Язык интерфейса: {args.ui_lang}")
    print(f"Языки тестов: {', '.join(args.test_langs)}")

    print("Генерация каталога...")
    content = generate_typst_document(fonts, ui_lang=args.ui_lang, test_langs=args.test_langs)

    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"✓ Каталог создан: {args.output}")
    print(f"  Путь: {os.path.join(script_dir, args.output)}")
    print(f"  Строк: {len(content.splitlines())}")
    print(f"  Размер: {len(content)} байт")
    print(f"\nЗапустите: make compile-fonts")


if __name__ == '__main__':
    main()
