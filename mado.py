# Mado (finestra)

import pygame
from jisho import TOTS, REPAS
from random import randint as rn
from pathlib import Path

from jisho import * # temporal

pygame.init()


screen_width, screen_height = pygame.display.get_desktop_sizes()[0]

WIDTH = screen_width*0.52
HEIGHT = screen_height*0.68
FONT = str(Path(__file__).parent / "NotoSansJP" / "static" / "NotoSansJP-ExtraBold.ttf")
FONT_COLOR = (0,0,0)
FONT_SIZE = 60
FONT_WEIGHT = 700

# Es pot canviar el diccionari en funció de què es vol estudiar, en el futur potser es pot fer directament des del programa encès
SHIJO = TOTS # De moment, les opcions són TOTS, REPAS, o ULTIMA_CLASSE (categories de l'última classe, més ben dit)

mado = pygame.display.set_mode((WIDTH, HEIGHT)) # returns a surface (everything in pygame are surfaces)
pygame.display.set_caption("Pràctica de japonès, しじょ")
mateusz_urbanowicz_art = pygame.image.load("Mateusz_Urbanowicz_art.webp").convert()
mateusz_urbanowicz_art = pygame.transform.scale(mateusz_urbanowicz_art, (WIDTH, HEIGHT))
font = pygame.font.Font(FONT, size=FONT_SIZE)

overlay = pygame.Surface((WIDTH, HEIGHT)) # To darken a bit the background
overlay.fill((255,150,0))
overlay.set_alpha(150) # 0 is transparent, 255 is solid color

all_words_catalan = [word for word in SHIJO]
all_words_nihongo = [SHIJO[word] for word in SHIJO]

def Answer(possible_answers, definitive_answer, answer):
    answer = "".join(answer.split()).lower().replace(",","")
    possible_answers = ["".join(posan.split()).lower().replace(",","") for posan in possible_answers]
    definitive_answer = ["".join(defan.split()).lower().replace(",","") for defan in definitive_answer]
    if answer in possible_answers or definitive_answer[-1] in possible_answers:
        return True
    else:
        return False

# A game in pygame is a loop that does everything
running = True
word = all_words_catalan[rn(0,len(all_words_catalan)-1)]
answer = ""
show_word = False
definitive_answer = []

while running:

    # Background
    mado.blit(mateusz_urbanowicz_art, (0,0))
    mado.blit(overlay, (0,0))

    # Words
    text = font.render(word, True, FONT_COLOR)
    text_rect = text.get_rect(center=(WIDTH/2, HEIGHT/3))
    mado.blit(text, text_rect)

    paraula = font.render(answer if definitive_answer == [] else definitive_answer[-1], True, FONT_COLOR)
    paraula_rect = paraula.get_rect(center=(WIDTH/2, HEIGHT*2/3))
    mado.blit(paraula, paraula_rect)

    shown_word = font.render(SHIJO[word][-1] if show_word else None, True, FONT_COLOR)
    shown_word_rect = shown_word.get_rect(center=(WIDTH/2, HEIGHT/2))
    mado.blit(shown_word, shown_word_rect)

    correct_first_try = True # Si t'equivoques, la paraula seguirà a la llista

    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif event.key == pygame.K_RETURN:
                possible_answers = [pa for pa in SHIJO[word]]
                definitive_answer = definitive_answer if definitive_answer != [] else [""]
                print(definitive_answer)
                if Answer(possible_answers, definitive_answer, answer):
                    print("CORRECTE!")
                    if correct_first_try:
                        all_words_catalan.remove(word)
                    word = all_words_catalan[rn(0,len(all_words_catalan)-1)]
                    answer = ""
                    definitive_answer = []
                    correct_at_first = True
                    print(f"Queda {all_words_catalan}")
                else:
                    print("INCORRECTE")
                    answer = ""
                    definitive_answer = []
                    correct_at_first = False
            elif event.key == pygame.K_TAB:
                print("I show it now" if not show_word else "I hide it")
                show_word = True if not show_word else False
            elif event.key == pygame.K_BACKSPACE and answer != []:
                mods = pygame.key.get_mods()
                if mods & pygame.KMOD_CTRL:
                    print("HO BORRO TOT")
                    answer = ""
                    definitive_answer = []
                else:
                    answer = answer[:-1]
            elif event.key == pygame.K_UP:
                print("SSSSKIP")
                all_words_catalan.remove(word)
                word = all_words_catalan[rn(0,len(all_words_catalan)-1)]
                answer = ""
                definitive_answer = []
                correct_at_first = True

        elif event.type == pygame.TEXTINPUT:
            answer += event.text

        elif event.type == pygame.TEXTEDITING and event.text != "":
            answer = event.text
            definitive_answer.append(event.text)


    pygame.display.flip()

pygame.quit()