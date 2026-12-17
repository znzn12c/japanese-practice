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
    "dia 20": ("hatsuka", "はつか"),
    "QUALSEVOL DIA (27)": ("nijuushichinichi", "にじゅうしちにち"),
    "matí": ("kesa", "けさ"),

}

# Iro
iro = {
    "blanc": ("shiro", "しろ"),
    "taronja": ("orengi", "おれんぎ", "オレンギ"),
    "groc": ("kiiro", "きいろ"),
    "blau": ("ao", "あお"),
    "vermell": ("aka", "あか"),
    "marró": ("chairo", "ちゃいろ"), # color de tè
    "rosa": ("pinku", "ぴんく", "ピンク"),
    "gris": ("haiiro", "はいいろ"), # color de cendra
    "verd": ("midori", "みどり"),
    "negre": ("kuro", "くろ")
}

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
    "caixer": ("teninsan", "てにｎ"),
    "client": ("okyakusan", "おきゃくさん"),
    "professor": ("kyoushi", "きょうし"),
    "estudiant": ("gakusei", "がくせい")
}

# Kuni
kuni = {
    "Anglaterra": ("igirisu", "いぎりす", "イギリス"),
    "França": ("furansu", "ふらんす", "フランス"),
    "Alemanya": ("doitsu", "どいつ", "ドイツ"),
    "Xina": ("chuugoku", "ちゅうごく"),
    "Korea": ("kankoku", "かんこく"),
    "Japó": ("nihon", "にほん")
}

# Kaiwa (converses)
kaiwa = {
    "Qui ets?": ("anata wa, dare desuka", "anata wa, donata desuka", "あなたはだれですか", "あなたはどなたですか"),
    "Com et dius?": ("onamae wa nan desuka", "おなまえはなんですか"),
    "Gràcies": ("arigatougozaimasu", "arigatougozaimasuta", "ありがとうございます", "ありがとうございますた"),
    "Com estàs?": ("genki desuka", "げんきですか"),
    "Estic bé": ("hai, genku desu", "はい、げんきです"),
    "Estic mig mig": ("maa maa, desu", "まあまあ、です"),
    "No estic bé": ("iie, jyaarimasen", "いいえじゃありません"),
}

# Adjectius
adjectius = {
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
    "sal": ("shio", "しお"),
    "sucre": ("satoo", "さとう"),
    "cru": ("nama", "なま"),
    "ordi": ("mugi", "むぎ"),
    "gra d'arròs": ("gome", "ごめ"),
    "ou": ("tamago", "たまご"),
    "préssec": ("momo", "もも"),
    "pruna": ("sumomo", "すもも"),
    "bastonets": ("hashi", "はし"),
    "resposa bastonets": ("hashioki", "はしおき"),
    "llegums": ("mame", "まめ"),
}

# Animals
doobutsu = {
    "ocell": ("tori", "とり"),
    "esquirol": ("risu", "りす"),
    "elefant": ("zoo", "ぞう"),
    "hipopòtam": ("kaba", "かば"),
    "conill": ("usagi", "うさぎ"),
    "panda": ("panda", "パンダ", "ぱんだ"),
    "koala": ("koala", "コアラ", "こあら"),
    "girafa": ("kirin", "きりん"),
    "mussol": ("fukuro", "ふくろう"),
    "prerezós": ("namakemono", "なまけもの"),
    "mico": ("maru", "まる"),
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
    "ploma": ("pen", "ペン", "ぺん"),
    "bolígraf": ("boorupen", "ボルペン"),
}

# A classe
classe = {
    "llegeix": ("yonde", "よんで"),
    "escolta": ("kiite", "きいて"),
    "mira": ("mite", "みて"),
    "repeteix": ("kurikaeshite", "くりかえして"),
    "para el carro": ("chotto matte kudasai", "ちょっとまってください"),
    "una altra vegada": ("moo ichido onegaishimasu", "もういちどおねがいします"),
    "pregunta": ("shitsumon", "しつもん"),
    "alguna pregunta?": ("shitsumonga", "しつもんが"),
    "següent": ("tsugi", "つぎ"),
    "últim": ("saigo", "さいご"),
    "així és": ("soodesu", "そうです"), # també podria ser "correcte"
    "incorrecte": ("chigaimasu", "ちがいます"),
    "cert": ("maru", "まる"),
    "fals": ("batsu", "ばつ"),
    "som-hi": ("dewa", "でわ")
}

# Bajo (llocs), ばじょ
bajo = {
    "classe": ("kyoushitsu", "きょうしつ"),
    "habitació": ("heya", "へや"),
    "oficina": ("ofisu", "jimusho", "じむしょ", "オフィス"),
    "lavabo": ("toire", "otearai", "トイレ", "おてあらい"),
    "ascensor": ("ereveetaa", "えれべたあ", "エレベーター"),
    "escales mecàniques": ("ecareetaa", "エカレーター"),
    "escales": ("kaidan", "かいだん")
}

# Shijo (general)
general = {
    "tela": ("nuno", "ぬの"),
    "tos": ("seki", "せき"),
    "mentida": ("uso", "うそ"),
    "terra": ("tsuchi", "つち"),
    "vertical": ("tate", "たて"), # altura, allargada, vertical,
    "negació": ("hitei", "ひてい"),
    "arbre": ("ki", "き"),
    "aire": ("kuuki", "くうき"),
    "passat": ("kako", "かこ"),
    "avui": ("kyou", "きょう")
}

# Família
familia = {
    "filla": ("musume", "むすめ"),
    "fill": ("musuko", "むすこ")
}

# Partícules
particules = {
    "partícula idioma": ("go", "ご"),
    "partícula persona": ("jin", "じん", "人"),
    "partícula propietat": ("dare", "だれ"), # si està clar, es pot ometre
    "partícula lloc": ("doko", "どこ"),
}

# Kore, sore, are i companyia
koresoreare = {
    "Esto, eso, aquello": ("kore, sore, are", "これ、それ、あれ"),
    "Aquí, ahi, allá": ("koko, soko, asoko", "ここ、そこ、あそこ"),
    "Este libro, ese libro, aquel libro": ("kono hon, sono hon, ano hon", "このほん、そのほん、あのほん"),
}


TOTS = karendaa | iro | persones | shokugyo | kuni | kaiwa | adjectius | karada | menjar | doobutsu | escolar | classe | bajo | general | familia | particules | koresoreare
REPAS = adjectius | menjar | escolar | classe | bajo | general | familia
ULTIMA_CLASSE = None