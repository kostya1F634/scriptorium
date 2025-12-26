#set page(margin: 1.5cm, numbering: "1")
#set text(size: 10pt, lang: "ru")

// Убираем нумерацию у заголовков второго уровня (названия шрифтов)
#show heading.where(level: 2): it => {
  block(above: 1.4em, below: 0.8em)[
    #text(size: 13pt, weight: "bold", fill: rgb("#444"))[#it.body]
  ]
}

// Титульная страница
#page[
  #set align(center + horizon)

  #text(size: 24pt, weight: "bold")[
    Каталог шрифтов Typst
  ]

  #v(2em)

  #text(size: 14pt)[
    Полный справочник всех доступных шрифтов
  ]

  #v(1em)

  #text(size: 12pt, fill: rgb("#666"))[
    Автоматически сгенерировано
  ]

  #v(0.5em)

  #text(size: 11pt, fill: rgb("#888"))[
    26.12.2025 02:21
  ]

  #v(2em)

  #block(
    width: 80%,
    inset: 15pt,
    fill: rgb("#f0f0f0"),
    radius: 5pt
  )[
    #text(size: 10pt)[
      Всего шрифтов: *321*

      #v(0.5em)

      Каждый шрифт представлен с образцами текста, демонстрацией различных стилей, размеров и математических символов.
    ]
  ]
]

// Содержание
#page[
  #outline(
    title: [Содержание],
    indent: auto,
  )
]

// Функция для отображения образца шрифта
#let font-sample(font-name) = {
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

    // Базовый текст
    #text(size: 11pt)[
      Съешь ещё этих мягких французских булок, да выпей чаю. The quick brown fox jumps over the lazy dog.
    ]
    #line(length: 100%, stroke: 0.5pt + rgb("#ddd"))
    #v(0.3em)

    // Стили текста
    #text(size: 10pt)[
      *Жирный текст* | _Курсив_ | *_Жирный курсив_* | #underline[Подчеркнутый] | #strike[Зачеркнутый]
    ]

    // Text styles (EN)
    #text(size: 10pt)[
      *Bold text* | _Italic text_ | *_Bold Italic text_* | #underline[Underlined text] | #strike[Strikethrough text]
    ]

    #line(length: 100%, stroke: 0.5pt + rgb("#ddd"))
    #v(0.3em)

    // Размеры
    #text(size: 8pt)[Мелкий текст (8pt)] |
    Обычный текст (10pt) |
    #text(size: 12pt)[Крупный текст (12pt)] |
    #text(size: 14pt)[Заголовок (14pt)]

    // Sizes (EN)
    #text(size: 8pt)[Small text (8pt)] |
    Normal text (10pt) |
    #text(size: 12pt)[Large text (12pt)] |
    #text(size: 14pt)[Heading text (14pt)]

    #line(length: 100%, stroke: 0.5pt + rgb("#ddd"))
    #v(0.3em)

    // Практические примеры
    #text(size: 10pt)[

      Цена товара: 1234.56 руб. (скидка 15%). Телефон: +7-900-123-45-67. Email: info\@company.ru

      Product price: \$1234.56 USD (15% discount). Phone: +1-800-123-4567. Contact: support\@example.com

    ]
    #line(length: 100%, stroke: 0.5pt + rgb("#ddd"))
    #v(0.3em)

    // Цифры и специальные символы
    #text(size: 9pt)[
      0123456789 | + - × ÷ = ≠ ≈ ± ∞ √ ∑ ∫ | % № ° § ¶ © ® ™ | α β γ δ ε π σ ω | « » " " ' '
    ]
  ]
  v(0.8em)
}


// Заголовок раздела с образцами
= Образцы шрифтов

== Adwaita Mono
#font-sample("Adwaita Mono")

== Adwaita Sans
#font-sample("Adwaita Sans")

== Blackcraft
#font-sample("Blackcraft")

== Cantarell
#font-sample("Cantarell")

== Carlito
#font-sample("Carlito")

== CMU Bright
#font-sample("CMU Bright")

== CMU Classical Serif
#font-sample("CMU Classical Serif")

== CMU Concrete
#font-sample("CMU Concrete")

== CMU Sans Serif
#font-sample("CMU Sans Serif")

== CMU Serif
#font-sample("CMU Serif")

== CMU Serif Extra
#font-sample("CMU Serif Extra")

== CMU Serif Upright
#font-sample("CMU Serif Upright")

== CMU Typewriter Text
#font-sample("CMU Typewriter Text")

== CMU Typewriter Text Variable Width
#font-sample("CMU Typewriter Text Variable Width")

== Correction Brush
#font-sample("Correction Brush")

== Correction Tape
#font-sample("Correction Tape")

== DatCub
#font-sample("DatCub")

== DejaVu Math TeX Gyre
#font-sample("DejaVu Math TeX Gyre")

== DejaVu Sans
#font-sample("DejaVu Sans")

== DejaVu Sans Mono
#font-sample("DejaVu Sans Mono")

== DejaVu Serif
#font-sample("DejaVu Serif")

== Fedra Sans Pro
#font-sample("Fedra Sans Pro")

== Fedra Sans Pro Book
#font-sample("Fedra Sans Pro Book")

== Fedra Serif A Pro
#font-sample("Fedra Serif A Pro")

== Fedra Serif A Pro Book
#font-sample("Fedra Serif A Pro Book")

== Fedra Serif B Pro
#font-sample("Fedra Serif B Pro")

== Fedra Serif B Pro Book
#font-sample("Fedra Serif B Pro Book")

== Grape Nuts
#font-sample("Grape Nuts")

== Gridtile
#font-sample("Gridtile")

== Hack
#font-sample("Hack")

== Hack Nerd Font
#font-sample("Hack Nerd Font")

== Hack Nerd Font Mono
#font-sample("Hack Nerd Font Mono")

== Hack Nerd Font Propo
#font-sample("Hack Nerd Font Propo")

== JACKPORT COLLEGE NCV
#font-sample("JACKPORT COLLEGE NCV")

== JACKPORT GREEK NCV
#font-sample("JACKPORT GREEK NCV")

== JACKPORT REGULAR NCV
#font-sample("JACKPORT REGULAR NCV")

== JetBrains Mono
#font-sample("JetBrains Mono")

== JetBrains Mono NL
#font-sample("JetBrains Mono NL")

== Liberation Mono
#font-sample("Liberation Mono")

== Liberation Sans
#font-sample("Liberation Sans")

== Liberation Serif
#font-sample("Liberation Serif")

== Libertinus Serif
#font-sample("Libertinus Serif")

== Lilex Nerd Font
#font-sample("Lilex Nerd Font")

== Lilex Nerd Font Mono
#font-sample("Lilex Nerd Font Mono")

== Lilex Nerd Font Propo
#font-sample("Lilex Nerd Font Propo")

== MesloLGS NF
#font-sample("MesloLGS NF")

== New Computer Modern
#font-sample("New Computer Modern")

== New Computer Modern Math
#font-sample("New Computer Modern Math")

== New Computer Modern Mono
#font-sample("New Computer Modern Mono")

== New Computer Modern Sans
#font-sample("New Computer Modern Sans")

== New York
#font-sample("New York")

== New York Extra Large
#font-sample("New York Extra Large")

== New York Large
#font-sample("New York Large")

== New York Small
#font-sample("New York Small")

== Noto Color Emoji
#font-sample("Noto Color Emoji")

== Noto Fangsong KSS Rotated
#font-sample("Noto Fangsong KSS Rotated")

== Noto Fangsong KSS Vertical
#font-sample("Noto Fangsong KSS Vertical")

== Noto Kufi Arabic
#font-sample("Noto Kufi Arabic")

== Noto Music
#font-sample("Noto Music")

== Noto Naskh Arabic
#font-sample("Noto Naskh Arabic")

== Noto Naskh Arabic UI
#font-sample("Noto Naskh Arabic UI")

== Noto Nastaliq Urdu
#font-sample("Noto Nastaliq Urdu")

== Noto Rashi Hebrew
#font-sample("Noto Rashi Hebrew")

== Noto Sans
#font-sample("Noto Sans")

== Noto Sans Adlam
#font-sample("Noto Sans Adlam")

== Noto Sans Adlam Unjoined
#font-sample("Noto Sans Adlam Unjoined")

== Noto Sans Anatolian Hieroglyphs
#font-sample("Noto Sans Anatolian Hieroglyphs")

== Noto Sans Arabic
#font-sample("Noto Sans Arabic")

== Noto Sans Arabic UI
#font-sample("Noto Sans Arabic UI")

== Noto Sans Armenian
#font-sample("Noto Sans Armenian")

== Noto Sans Avestan
#font-sample("Noto Sans Avestan")

== Noto Sans Balinese
#font-sample("Noto Sans Balinese")

== Noto Sans Bamum
#font-sample("Noto Sans Bamum")

== Noto Sans Bassa Vah
#font-sample("Noto Sans Bassa Vah")

== Noto Sans Batak
#font-sample("Noto Sans Batak")

== Noto Sans Bengali
#font-sample("Noto Sans Bengali")

== Noto Sans Bengali UI
#font-sample("Noto Sans Bengali UI")

== Noto Sans Bhaiksuki
#font-sample("Noto Sans Bhaiksuki")

== Noto Sans Brahmi
#font-sample("Noto Sans Brahmi")

== Noto Sans Buginese
#font-sample("Noto Sans Buginese")

== Noto Sans Buhid
#font-sample("Noto Sans Buhid")

== Noto Sans Canadian Aboriginal
#font-sample("Noto Sans Canadian Aboriginal")

== Noto Sans Carian
#font-sample("Noto Sans Carian")

== Noto Sans Caucasian Albanian
#font-sample("Noto Sans Caucasian Albanian")

== Noto Sans Chakma
#font-sample("Noto Sans Chakma")

== Noto Sans Cham
#font-sample("Noto Sans Cham")

== Noto Sans Cherokee
#font-sample("Noto Sans Cherokee")

== Noto Sans Chorasmian
#font-sample("Noto Sans Chorasmian")

== Noto Sans CJK HK
#font-sample("Noto Sans CJK HK")

== Noto Sans CJK JP
#font-sample("Noto Sans CJK JP")

== Noto Sans CJK KR
#font-sample("Noto Sans CJK KR")

== Noto Sans CJK SC
#font-sample("Noto Sans CJK SC")

== Noto Sans CJK TC
#font-sample("Noto Sans CJK TC")

== Noto Sans Coptic
#font-sample("Noto Sans Coptic")

== Noto Sans Cuneiform
#font-sample("Noto Sans Cuneiform")

== Noto Sans Cypriot
#font-sample("Noto Sans Cypriot")

== Noto Sans Cypro Minoan
#font-sample("Noto Sans Cypro Minoan")

== Noto Sans Deseret
#font-sample("Noto Sans Deseret")

== Noto Sans Devanagari
#font-sample("Noto Sans Devanagari")

== Noto Sans Devanagari UI
#font-sample("Noto Sans Devanagari UI")

== Noto Sans Duployan
#font-sample("Noto Sans Duployan")

== Noto Sans EgyptHiero
#font-sample("Noto Sans EgyptHiero")

== Noto Sans Elbasan
#font-sample("Noto Sans Elbasan")

== Noto Sans Elymaic
#font-sample("Noto Sans Elymaic")

== Noto Sans Ethiopic
#font-sample("Noto Sans Ethiopic")

== Noto Sans Georgian
#font-sample("Noto Sans Georgian")

== Noto Sans Glagolitic
#font-sample("Noto Sans Glagolitic")

== Noto Sans Gothic
#font-sample("Noto Sans Gothic")

== Noto Sans Grantha
#font-sample("Noto Sans Grantha")

== Noto Sans Gujarati
#font-sample("Noto Sans Gujarati")

== Noto Sans Gujarati UI
#font-sample("Noto Sans Gujarati UI")

== Noto Sans Gunjala Gondi
#font-sample("Noto Sans Gunjala Gondi")

== Noto Sans Gurmukhi
#font-sample("Noto Sans Gurmukhi")

== Noto Sans Gurmukhi UI
#font-sample("Noto Sans Gurmukhi UI")

== Noto Sans Hanifi Rohingya
#font-sample("Noto Sans Hanifi Rohingya")

== Noto Sans Hanunoo
#font-sample("Noto Sans Hanunoo")

== Noto Sans Hatran
#font-sample("Noto Sans Hatran")

== Noto Sans Hebrew
#font-sample("Noto Sans Hebrew")

== Noto Sans ImpAramaic
#font-sample("Noto Sans ImpAramaic")

== Noto Sans Indic Siyaq Numbers
#font-sample("Noto Sans Indic Siyaq Numbers")

== Noto Sans Inscriptional Parthian
#font-sample("Noto Sans Inscriptional Parthian")

== Noto Sans InsPahlavi
#font-sample("Noto Sans InsPahlavi")

== Noto Sans Javanese
#font-sample("Noto Sans Javanese")

== Noto Sans Kaithi
#font-sample("Noto Sans Kaithi")

== Noto Sans Kannada
#font-sample("Noto Sans Kannada")

== Noto Sans Kannada UI
#font-sample("Noto Sans Kannada UI")

== Noto Sans Kawi
#font-sample("Noto Sans Kawi")

== Noto Sans Kayah Li
#font-sample("Noto Sans Kayah Li")

== Noto Sans Kharoshthi
#font-sample("Noto Sans Kharoshthi")

== Noto Sans Khmer
#font-sample("Noto Sans Khmer")

== Noto Sans Khojki
#font-sample("Noto Sans Khojki")

== Noto Sans Khudawadi
#font-sample("Noto Sans Khudawadi")

== Noto Sans Lao
#font-sample("Noto Sans Lao")

== Noto Sans Lao Looped
#font-sample("Noto Sans Lao Looped")

== Noto Sans Lepcha
#font-sample("Noto Sans Lepcha")

== Noto Sans Limbu
#font-sample("Noto Sans Limbu")

== Noto Sans Linear A
#font-sample("Noto Sans Linear A")

== Noto Sans Linear B
#font-sample("Noto Sans Linear B")

== Noto Sans Lisu
#font-sample("Noto Sans Lisu")

== Noto Sans Lycian
#font-sample("Noto Sans Lycian")

== Noto Sans Lydian
#font-sample("Noto Sans Lydian")

== Noto Sans Mahajani
#font-sample("Noto Sans Mahajani")

== Noto Sans Malayalam
#font-sample("Noto Sans Malayalam")

== Noto Sans Malayalam UI
#font-sample("Noto Sans Malayalam UI")

== Noto Sans Mandaic
#font-sample("Noto Sans Mandaic")

== Noto Sans Manichaean
#font-sample("Noto Sans Manichaean")

== Noto Sans Marchen
#font-sample("Noto Sans Marchen")

== Noto Sans Masaram Gondi
#font-sample("Noto Sans Masaram Gondi")

== Noto Sans Math
#font-sample("Noto Sans Math")

== Noto Sans Mayan Numerals
#font-sample("Noto Sans Mayan Numerals")

== Noto Sans Medefaidrin
#font-sample("Noto Sans Medefaidrin")

== Noto Sans Meetei Mayek
#font-sample("Noto Sans Meetei Mayek")

== Noto Sans Mende Kikakui
#font-sample("Noto Sans Mende Kikakui")

== Noto Sans Meroitic
#font-sample("Noto Sans Meroitic")

== Noto Sans Miao
#font-sample("Noto Sans Miao")

== Noto Sans Modi
#font-sample("Noto Sans Modi")

== Noto Sans Mongolian
#font-sample("Noto Sans Mongolian")

== Noto Sans Mono
#font-sample("Noto Sans Mono")

== Noto Sans Mono CJK HK
#font-sample("Noto Sans Mono CJK HK")

== Noto Sans Mono CJK JP
#font-sample("Noto Sans Mono CJK JP")

== Noto Sans Mono CJK KR
#font-sample("Noto Sans Mono CJK KR")

== Noto Sans Mono CJK SC
#font-sample("Noto Sans Mono CJK SC")

== Noto Sans Mono CJK TC
#font-sample("Noto Sans Mono CJK TC")

== Noto Sans Mro
#font-sample("Noto Sans Mro")

== Noto Sans Multani
#font-sample("Noto Sans Multani")

== Noto Sans Myanmar
#font-sample("Noto Sans Myanmar")

== Noto Sans Nabataean
#font-sample("Noto Sans Nabataean")

== Noto Sans Nag Mundari
#font-sample("Noto Sans Nag Mundari")

== Noto Sans Nandinagari
#font-sample("Noto Sans Nandinagari")

== Noto Sans New Tai Lue
#font-sample("Noto Sans New Tai Lue")

== Noto Sans Newa
#font-sample("Noto Sans Newa")

== Noto Sans NKo
#font-sample("Noto Sans NKo")

== Noto Sans NKo Unjoined
#font-sample("Noto Sans NKo Unjoined")

== Noto Sans Nushu
#font-sample("Noto Sans Nushu")

== Noto Sans Ogham
#font-sample("Noto Sans Ogham")

== Noto Sans Ol Chiki
#font-sample("Noto Sans Ol Chiki")

== Noto Sans Old
#font-sample("Noto Sans Old")

== Noto Sans Old Hungarian
#font-sample("Noto Sans Old Hungarian")

== Noto Sans Old North Arabian
#font-sample("Noto Sans Old North Arabian")

== Noto Sans Old Permic
#font-sample("Noto Sans Old Permic")

== Noto Sans Old Persian
#font-sample("Noto Sans Old Persian")

== Noto Sans Old South Arabian
#font-sample("Noto Sans Old South Arabian")

== Noto Sans Old Turkic
#font-sample("Noto Sans Old Turkic")

== Noto Sans OldSogdian
#font-sample("Noto Sans OldSogdian")

== Noto Sans Oriya
#font-sample("Noto Sans Oriya")

== Noto Sans Osage
#font-sample("Noto Sans Osage")

== Noto Sans Osmanya
#font-sample("Noto Sans Osmanya")

== Noto Sans Pahawh Hmong
#font-sample("Noto Sans Pahawh Hmong")

== Noto Sans Palmyrene
#font-sample("Noto Sans Palmyrene")

== Noto Sans Pau Cin Hau
#font-sample("Noto Sans Pau Cin Hau")

== Noto Sans PhagsPa
#font-sample("Noto Sans PhagsPa")

== Noto Sans Phoenician
#font-sample("Noto Sans Phoenician")

== Noto Sans PsaPahlavi
#font-sample("Noto Sans PsaPahlavi")

== Noto Sans Rejang
#font-sample("Noto Sans Rejang")

== Noto Sans Runic
#font-sample("Noto Sans Runic")

== Noto Sans Samaritan
#font-sample("Noto Sans Samaritan")

== Noto Sans Saurashtra
#font-sample("Noto Sans Saurashtra")

== Noto Sans Sharada
#font-sample("Noto Sans Sharada")

== Noto Sans Shavian
#font-sample("Noto Sans Shavian")

== Noto Sans Siddham
#font-sample("Noto Sans Siddham")

== Noto Sans SignWriting
#font-sample("Noto Sans SignWriting")

== Noto Sans Sinhala
#font-sample("Noto Sans Sinhala")

== Noto Sans Sinhala UI
#font-sample("Noto Sans Sinhala UI")

== Noto Sans Sogdian
#font-sample("Noto Sans Sogdian")

== Noto Sans Sora Sompeng
#font-sample("Noto Sans Sora Sompeng")

== Noto Sans Soyombo
#font-sample("Noto Sans Soyombo")

== Noto Sans Sundanese
#font-sample("Noto Sans Sundanese")

== Noto Sans Sunuwar
#font-sample("Noto Sans Sunuwar")

== Noto Sans Syloti Nagri
#font-sample("Noto Sans Syloti Nagri")

== Noto Sans Symbols
#font-sample("Noto Sans Symbols")

== Noto Sans Symbols 2
#font-sample("Noto Sans Symbols 2")

== Noto Sans Syriac
#font-sample("Noto Sans Syriac")

== Noto Sans Syriac Eastern
#font-sample("Noto Sans Syriac Eastern")

== Noto Sans Syriac Western
#font-sample("Noto Sans Syriac Western")

== Noto Sans Tagalog
#font-sample("Noto Sans Tagalog")

== Noto Sans Tagbanwa
#font-sample("Noto Sans Tagbanwa")

== Noto Sans Tai Le
#font-sample("Noto Sans Tai Le")

== Noto Sans Tai Tham
#font-sample("Noto Sans Tai Tham")

== Noto Sans Tai Viet
#font-sample("Noto Sans Tai Viet")

== Noto Sans Takri
#font-sample("Noto Sans Takri")

== Noto Sans Tamil
#font-sample("Noto Sans Tamil")

== Noto Sans Tamil Supplement
#font-sample("Noto Sans Tamil Supplement")

== Noto Sans Tamil UI
#font-sample("Noto Sans Tamil UI")

== Noto Sans Tangsa
#font-sample("Noto Sans Tangsa")

== Noto Sans Telugu
#font-sample("Noto Sans Telugu")

== Noto Sans Telugu UI
#font-sample("Noto Sans Telugu UI")

== Noto Sans Test
#font-sample("Noto Sans Test")

== Noto Sans Thaana
#font-sample("Noto Sans Thaana")

== Noto Sans Thai
#font-sample("Noto Sans Thai")

== Noto Sans Thai Looped
#font-sample("Noto Sans Thai Looped")

== Noto Sans Tifinagh
#font-sample("Noto Sans Tifinagh")

== Noto Sans Tifinagh Adrar
#font-sample("Noto Sans Tifinagh Adrar")

== Noto Sans Tifinagh Agraw Imazighen
#font-sample("Noto Sans Tifinagh Agraw Imazighen")

== Noto Sans Tifinagh Ahaggar
#font-sample("Noto Sans Tifinagh Ahaggar")

== Noto Sans Tifinagh Air
#font-sample("Noto Sans Tifinagh Air")

== Noto Sans Tifinagh APT
#font-sample("Noto Sans Tifinagh APT")

== Noto Sans Tifinagh Azawagh
#font-sample("Noto Sans Tifinagh Azawagh")

== Noto Sans Tifinagh Ghat
#font-sample("Noto Sans Tifinagh Ghat")

== Noto Sans Tifinagh Hawad
#font-sample("Noto Sans Tifinagh Hawad")

== Noto Sans Tifinagh Rhissa Ixa
#font-sample("Noto Sans Tifinagh Rhissa Ixa")

== Noto Sans Tifinagh SIL
#font-sample("Noto Sans Tifinagh SIL")

== Noto Sans Tifinagh Tawellemmet
#font-sample("Noto Sans Tifinagh Tawellemmet")

== Noto Sans Tirhuta
#font-sample("Noto Sans Tirhuta")

== Noto Sans Ugaritic
#font-sample("Noto Sans Ugaritic")

== Noto Sans Vai
#font-sample("Noto Sans Vai")

== Noto Sans Vithkuqi
#font-sample("Noto Sans Vithkuqi")

== Noto Sans Wancho
#font-sample("Noto Sans Wancho")

== Noto Sans Warang Citi
#font-sample("Noto Sans Warang Citi")

== Noto Sans Yi
#font-sample("Noto Sans Yi")

== Noto Sans Zanabazar Square
#font-sample("Noto Sans Zanabazar Square")

== Noto Serif
#font-sample("Noto Serif")

== Noto Serif Ahom
#font-sample("Noto Serif Ahom")

== Noto Serif Armenian
#font-sample("Noto Serif Armenian")

== Noto Serif Balinese
#font-sample("Noto Serif Balinese")

== Noto Serif Bengali
#font-sample("Noto Serif Bengali")

== Noto Serif CJK HK
#font-sample("Noto Serif CJK HK")

== Noto Serif CJK JP
#font-sample("Noto Serif CJK JP")

== Noto Serif CJK KR
#font-sample("Noto Serif CJK KR")

== Noto Serif CJK SC
#font-sample("Noto Serif CJK SC")

== Noto Serif CJK TC
#font-sample("Noto Serif CJK TC")

== Noto Serif Devanagari
#font-sample("Noto Serif Devanagari")

== Noto Serif Display
#font-sample("Noto Serif Display")

== Noto Serif Dives Akuru
#font-sample("Noto Serif Dives Akuru")

== Noto Serif Dogra
#font-sample("Noto Serif Dogra")

== Noto Serif Ethiopic
#font-sample("Noto Serif Ethiopic")

== Noto Serif Georgian
#font-sample("Noto Serif Georgian")

== Noto Serif Grantha
#font-sample("Noto Serif Grantha")

== Noto Serif Gujarati
#font-sample("Noto Serif Gujarati")

== Noto Serif Gurmukhi
#font-sample("Noto Serif Gurmukhi")

== Noto Serif Hebrew
#font-sample("Noto Serif Hebrew")

== Noto Serif Hentaigana
#font-sample("Noto Serif Hentaigana")

== Noto Serif Kannada
#font-sample("Noto Serif Kannada")

== Noto Serif Khitan Small Script
#font-sample("Noto Serif Khitan Small Script")

== Noto Serif Khmer
#font-sample("Noto Serif Khmer")

== Noto Serif Khojki
#font-sample("Noto Serif Khojki")

== Noto Serif Lao
#font-sample("Noto Serif Lao")

== Noto Serif Makasar
#font-sample("Noto Serif Makasar")

== Noto Serif Malayalam
#font-sample("Noto Serif Malayalam")

== Noto Serif Myanmar
#font-sample("Noto Serif Myanmar")

== Noto Serif NP Hmong
#font-sample("Noto Serif NP Hmong")

== Noto Serif Old Uyghur
#font-sample("Noto Serif Old Uyghur")

== Noto Serif Oriya
#font-sample("Noto Serif Oriya")

== Noto Serif Ottoman Siyaq
#font-sample("Noto Serif Ottoman Siyaq")

== Noto Serif Sinhala
#font-sample("Noto Serif Sinhala")

== Noto Serif Tamil
#font-sample("Noto Serif Tamil")

== Noto Serif Tangut
#font-sample("Noto Serif Tangut")

== Noto Serif Telugu
#font-sample("Noto Serif Telugu")

== Noto Serif Test
#font-sample("Noto Serif Test")

== Noto Serif Thai
#font-sample("Noto Serif Thai")

== Noto Serif Tibetan
#font-sample("Noto Serif Tibetan")

== Noto Serif Todhri
#font-sample("Noto Serif Todhri")

== Noto Serif Toto
#font-sample("Noto Serif Toto")

== Noto Serif Vithkuqi
#font-sample("Noto Serif Vithkuqi")

== Noto Serif Yezidi
#font-sample("Noto Serif Yezidi")

== Noto Traditional Nushu
#font-sample("Noto Traditional Nushu")

== Noto Znamenny Musical Notation
#font-sample("Noto Znamenny Musical Notation")

== OpenDyslexic
#font-sample("OpenDyslexic")

== PF Centro Sans Pro
#font-sample("PF Centro Sans Pro")

== PF Centro Sans Pro UBlack
#font-sample("PF Centro Sans Pro UBlack")

== PF Centro Serif Pro
#font-sample("PF Centro Serif Pro")

== PF Centro Slab Pro
#font-sample("PF Centro Slab Pro")

== Roboto
#font-sample("Roboto")

== SF Mono
#font-sample("SF Mono")

== SF Pro
#font-sample("SF Pro")

== SF Pro Display
#font-sample("SF Pro Display")

== SF Pro Rounded
#font-sample("SF Pro Rounded")

== SF Pro Text
#font-sample("SF Pro Text")

== Source Sans 3
#font-sample("Source Sans 3")

== Source Sans Pro
#font-sample("Source Sans Pro")

== Source Sans Variable
#font-sample("Source Sans Variable")

== SourceSans3VF
#font-sample("SourceSans3VF")

== Spartacus
#font-sample("Spartacus")

== Stezhok
#font-sample("Stezhok")

== Symbols Nerd Font
#font-sample("Symbols Nerd Font")

== Times New Roman
#font-sample("Times New Roman")

== Truetypewriter PolyglOTT
#font-sample("Truetypewriter PolyglOTT")

== TT2020Base
#font-sample("TT2020Base")

== UrbanSlavic
#font-sample("UrbanSlavic")

== Veselka 4F
#font-sample("Veselka 4F")

== Virgil 3 YOFF
#font-sample("Virgil 3 YOFF")

== Xiomara
#font-sample("Xiomara")
