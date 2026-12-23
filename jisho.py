# Shuffle random words to practice vocabulary
# Català, romaji i hiragana/katakana (i poc a poc kanji)

## JISHO (diccionaris)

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
    "dia 8": ("youka", "ようか"),
    "dia 9": ("kokonoka", "ここのか"),
    "dia 10": ("tooka", "とおか"),
    "dia 20": ("hatsuka", "はつか"),
    "QUALSEVOL DIA (27)": ("nijuushichinichi", "にじゅうしちにち"),
    "matí": ("kesa", "けさ"),
}

# Iro
iro = {
    "blanc": ("shiro", "しろ"),
    "taronja": ("orenji", "おれんじ", "オレンジ"),
    "groc": ("kiiro", "きいろ"),
    "blau": ("ao", "あお"),
    "vermell": ("aka", "あか"),
    "marró": ("chairo", "ちゃいろ"), # color de te
    "rosa": ("pinku", "ぴんく", "ピンク"),
    "gris": ("haiiro", "はいいろ"), # color de cendra
    "verd": ("midori", "みどり"),
    "negre": ("kuro", "くろ"),
}

# Persones
persones = {
    "ell": ("kare", "かれ"),
    "ella": ("kanojo", "かのじょ"),
}

# Shokugyou
shokugyou = {
    "matemàtic": ("suugakuka", "すうがくか"),
    "músic": ("ongakuka", "おんがくか"),
    "escriptor": ("sakka", "さっか"),
    "metge": ("isha", "いしゃ"),
    "empleat": ("kaishain", "かいしゃいん"),
    "caixer": ("ten'insan", "てんいんさん"),
    "client": ("okyakusan", "おきゃくさん"),
    "professor": ("kyoushi", "きょうし"),
    "estudiant": ("gakusei", "がくせい"),
}

# Kuni
kuni = {
    "Anglaterra": ("igirisu", "いぎりす", "イギリス"),
    "França": ("furansu", "ふらんす", "フランス"),
    "Alemanya": ("doitsu", "どいつ", "ドイツ"),
    "Xina": ("chuugoku", "ちゅうごく"),
    "Corea": ("kankoku", "かんこく"),
    "Japó": ("nihon", "にほん"),
}

# Kaiwa (converses)
kaiwa = {
    "Qui ets?": ("anata wa dare desu ka?", "anata wa donata desu ka?", "あなたはだれですか", "あなたはどなたですか"),
    "Com et dius?": ("onamae wa nan desu ka?", "おなまえはなんですか"),
    "Gràcies": ("arigatou gozaimasu", "arigatou gozaimashita", "ありがとうございます", "ありがとうございました"),
    "Com estàs?": ("genki desu ka?", "げんきですか"),
    "Estic bé": ("hai, genki desu", "はい、げんきです"),
    "Estic mig mig": ("maamaa desu", "まあまあです"),
    "No estic bé": ("iie, genki ja arimasen", "いいえ、げんきじゃありません"),
}

# Adjectius
adjectius = {
    "llarg": ("nagai", "ながい"),
    "gran": ("ookii", "おおきい"),
    "petit": ("chiisai", "ちいさい"),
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
    "genoll": ("hiza", "ひざ"),
}

# Menjar
menjar = {
    "sal": ("shio", "しお"),
    "sucre": ("satou", "さとう"),
    "cru": ("nama", "なま"),
    "ordi": ("mugi", "むぎ"),
    "gra d'arròs": ("kome", "こめ"),
    "ou": ("tamago", "たまご"),
    "préssec": ("momo", "もも"),
    "pruna": ("sumomo", "すもも"),
    "bastonets": ("hashi", "はし"),
    "reposabastonets": ("hashioki", "はしおき"),
    "llegums": ("mame", "まめ"),
}

# Animals
doubutsu = {
    "ocell": ("tori", "とり"),
    "esquirol": ("risu", "りす"),
    "elefant": ("zou", "ぞう"),
    "hipopòtam": ("kaba", "かば"),
    "conill": ("usagi", "うさぎ"),
    "panda": ("panda", "パンダ", "ぱんだ"),
    "koala": ("koara", "コアラ", "こあら"),
    "girafa": ("kirin", "きりん"),
    "mussol": ("fukurou", "ふくろう"),
    "peresós": ("namakemono", "なまけもの"),
    "mico": ("saru", "さる"),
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
    "rellotge": ("tokei", "とけい"),
    "diccionari": ("jisho", "じしょ"),
    "clau": ("kagi", "かぎ"),
    "ploma": ("pen", "ペン", "ぺん"),
    "bolígraf": ("boorupen", "ボールペン"),
}

# A classe
classe = {
    "llegeix": ("yonde", "よんで"),
    "escolta": ("kiite", "きいて"),
    "mira": ("mite", "みて"),
    "repeteix": ("kurikaeshite", "くりかえして"),
    "para el carro": ("chotto matte kudasai", "ちょっとまってください"),
    "una altra vegada": ("mou ichido onegaishimasu", "もういちどおねがいします"),
    "pregunta": ("shitsumon", "しつもん"),
    "alguna pregunta?": ("shitsumon ga arimasu ka?", "しつもんがありますか"),
    "següent": ("tsugi", "つぎ"),
    "últim": ("saigo", "さいご"),
    "així és": ("sou desu", "そうです"), # també podria ser "correcte"
    "incorrecte": ("chigaimasu", "ちがいます"),
    "cert": ("maru", "まる"),
    "fals": ("batsu", "ばつ"),
    "som-hi": ("dewa", "では"),
}

# Basho (llocs), ばしょ
basho = {
    "classe": ("kyoushitsu", "きょうしつ"),
    "habitació": ("heya", "へや"),
    "oficina": ("ofisu", "jimusho", "オフィス", "じむしょ"),
    "lavabo": ("toire", "otearai", "トイレ", "おてあらい"),
    "ascensor": ("erebeetaa", "えれべえたあ", "エレベーター"),
    "escales mecàniques": ("esukareetaa", "エスカレーター"),
    "escales": ("kaidan", "かいだん"),
}

# General
general = {
    "tela": ("nuno", "ぬの"),
    "tos": ("seki", "せき"),
    "mentida": ("uso", "うそ"),
    "terra": ("tsuchi", "つち"),
    "vertical": ("tate", "たて"), # altura, allargada, vertical
    "negació": ("hitei", "ひてい"),
    "arbre": ("ki", "き"),
    "aire": ("kuuki", "くうき"),
    "passat": ("kako", "かこ"),
    "avui": ("kyou", "きょう"),
}

# Família
familia = {
    "filla": ("musume", "むすめ"),
    "fill": ("musuko", "むすこ"),
}

# Partícules i pronoms
particules_i_pronoms = {
    "qui": ("dare", "donata" "だれ", "どなた"), # si està clar, es pot ometre
    "què": ("nan", "nani", "なん", "なに"),
    "on": ("doko", "どこ"),
    "quan": ("itsu", "いつ"),
    "com": ("dou", "どう"),
    "per què?": ("doushite", "どうして"),
    "quants?": ("ikutsu", "いくつ"),
    "partícula tema": ("wa", "は"),
    "partícula \nsubjecte gramatical": ("ga", "が"),
    "partícula \ncomplement directe": ("o", "を"),
    "parícula possessió": ("no", "の"),
    "partícula també/tampoc": ("mo", "も"),
    "partícula destinació, \nubicació, existència, \ntemps concret,  \nfinalitat, CD": ("ni", "に"),
    "partícula direcció": ("e", "へ"),
    "partícula \nlloc on es fa una acció,\nmitjà, causa, límit": ("de", "で"),
    "partícula origen, \npunt de partida \n(des de; a final de la frase \n indica perquè)": ("kara", "から"),
    "partícula destí temporal \n(fins a; 'till')": ("made", "まで"),
    "i": ("to", "と"),
    "partícula que \n indica pregunta": ("ka", "か"),
    "oi? \n(partícula confirmació)": ("ne", "ね"),
    "partícula èmfasi": ("yo", "よ"),
    "indicació idioma": ("go", "ご"),
    "indicació nacionalitat": ("jin", "じん", "人"),
}

# Casos específics de "partícules i pronoms"
especifics = {
    "com fer-ho \n(afirmació)": ("dou yatte", "どうやって"),
    "quin \n(entre tres coses o més)": ("dore", "どれ"),
    "quin \n(entre dos)": ("dochira", "どちら"),
    "quin \n(+ substantiu)": ("dono", "どの"),
    "de quin tipus": ("don'na", "どんな"),
}

# Kore, sore, are i companyia
koresoreare = {
    "això, \nallò (a prop teu), \nallò": ("kore, sore, are", "これ、それ、あれ"),
    "aquí, \nallí (a prop teu), \nallà": ("koko, soko, asoko", "ここ、そこ、あそこ"),
    "aquest llibre, \naquest llibre (teu), \naquell llibre": ("kono hon, sono hon, ano hon", "このほん、そのほん、あのほん"),
}


TOTS = karendaa | iro | persones | shokugyou | kuni | kaiwa | adjectius | karada | menjar | doubutsu | escolar | classe | basho | general | familia | particules_i_pronoms | especifics | koresoreare
REPAS = adjectius | menjar | escolar | classe | basho | general | familia
ULTIMA_CLASSE = None