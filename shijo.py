# Shuffle random words to practice vocabulary
# Català, romaji i hiragana/katakana (i poc a poc kanji)

## SHIJO (diccionaris)

# Karendaa
karendaa = {
    "dia": ("nichi", "にち", "日"),
    "mes": ("getsu", "げつ", "月"),
    "dilluns": ("getsuyoubi", "げつようび"),
    "dimarts": ("kayoubi", "かようび"),
    "dimecres": ("suiyoubi", "すいようび"),
    "dijous": ("mokuyoubi", "もくようび"),
    "divendres": ("kinyoubi", "きにょうび"),
    "dissabte": ("doyoubi", "どようび"),
    "diumenge": ("nichiyoubi", "にちようび"),
    "dia 1": ("tsuitachi", "ついたち"),
    "dia 2": ("futsuka", "ふつか"),
    "dia 3": ("mikka", "みっか"),
    "dia 4": ("yokka", "よっか"),
    "dia 5": ("itsuka", "いつか"),
    "dia 6": ("muika", "むいか"),
    "dia 7": ("nanoka", "なのか"),
    "dia 8": ("yoka", "よか"),
    "dia 9": ("kokonoka", "ここのか"),
    "dia 10": ("toka", "とか"),
    "QUALSEVOL DIA (27)": ("nijuushichinichi", "にじゅうしちにち"),
    "matí": ("kesa", "けさ"),

}

# Iro
iro = {}

# Persones
persones = {
    "ell": ("kare", "かれ"),
    "ella": ("kanojo", "かのじょ")
}

# Shokugyo
shokugyo = {
    "matemàtic": ("suugakuka", "すうがくか"),
    "músic": ("ongakuka", "おんがくか"),
    "escriptor": ("sakka", "さっか"),
    "metge": ("isha", "いしゃ"),
    "empleat": ("kaishain", "かいしゃいん"),
    "caixer": ("tenin", "てにｎ"),
    "client": ("okyakusan", "おきゃくさん")
}

# Kuni
kuni = {
    "Anglaterra": ("igirisu", "イギリス"),
    "França": ("furansu", "フランス"),
    "Alemanya": ("doitsu", "ドイツ"),
    "Xina": ("chuugoku", "ちゅうごく"),
    "Korea": ("kankoku", "かんこく"),
    "Japó": ("nihon", "にほん")
}

# Converses
converses = {
    "Qui ets?": ("anata wa, dare desuka", "anata wa, donata desuka", "あなたはだれですか", "あなたはどなたですか"),
    "Com et dius?": ("onamae wa nan desuka", "おなまえはなんですか"),
    "gràcies": ("arigatougozaimasu", "arigatougozaimasuta", "ありがとうございます", "ありがとうございますた"),
}

# Mesures
mesures = {
    "llarg": ("nagai", "ながい"),
    "gran": ("ookii", "おおきい"),
    "petit": ("chiisai", "ちいさい")
}

# Karada (parts del cos)
karada = {
    "cap": ("atama", "あたま"),
    "cara": ("kao", "かお"),
    "cabells": ("kami", "かみ"),
    "ulls": ("me", "め"),
    "nas": ("hana", "はな"),
    "boca": ("kuchi", "くち"),
    "orelles": ("mimi", "みみ"),
    "coll": ("kubi", "くび"),
    "espatlles": ("kata", "かた"),
    "colze": ("hiji", "ひじ"),
    "genoll": ("hiza", "ひざ")
}

# Menjar
menjar = {
    "s": ""
}

# Escolar
escolar = {
    "llapis": ("empitsu", "えんぴつ"),
    "llibre": ("hon", "ほん"),
    "cadira": ("isu", "いす"),
    "paraigua": ("kasa", "かさ"),
    "llibreta": ("nooto", "ノート", "のおと"), # si la conversió a katakana no és automàtica, a l'hora de practicar es pot escriure directament en hiragana
    "taula": ("teeburu", "テーブル", "てえぶる"),
    "escriptori": ("tsukue", "つくえ"),
    "rellotge": ("tokee", "とけい"),
    "diccionari": ("shijo", "しじょ"),
    "clau": ("kagi", "かぎ"),
    "ploma": ("pen", "ペン"),
    "bolígraf": ("boorupen", "ボルペン"),
}

# A classe
classe = {
    "llegeix": ("yonde", "よんで"),
    "s": ""
}

# Shijo (general)
general = {
    "tela": ("nuno", "ぬの"),
    "s": ""
}


TOTS = karendaa | iro | persones | shokugyo | kuni | converses | mesures | karada | menjar | escolar | classe | general