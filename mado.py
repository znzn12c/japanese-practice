# Mado (finestra)

import pygame
from shijo import TOTS
from random import randint as rn

pygame.init()

WIDTH = 998
HEIGHT = 735
FONT = None # Should support japanese writing
FONT_COLOR = (0,0,0)
FONT_SIZE = 50

mado = pygame.display.set_mode((WIDTH, HEIGHT)) # returns a surface (everything in pygame are surfaces)
mateusz_urbanowicz_art = pygame.image.load("Mateusz_Urbanowicz_art.webp").convert()
mateusz_urbanowicz_art = pygame.transform.scale(mateusz_urbanowicz_art, (WIDTH, HEIGHT))
font = pygame.font.Font(FONT, size=FONT_SIZE)

overlay = pygame.Surface((WIDTH, HEIGHT)) # To darken a bit the background
overlay.fill((255,150,0))
overlay.set_alpha(150) # 0 is transparent, 255 is solid color

all_words_catalan = [word for word in TOTS]
all_words_nihongo = [TOTS[word] for word in TOTS]

# A game in pygame is a loop that does everything
running = True
word = all_words_catalan[rn(0,len(all_words_catalan)-1)]
answer = ""
while running:

    mado.blit(mateusz_urbanowicz_art, (0,0))
    mado.blit(overlay, (0,0))
    text = font.render(word, True, FONT_COLOR)
    text_rect = text.get_rect(center=(WIDTH/2, HEIGHT/3))
    mado.blit(text, text_rect)

    paraula = font.render(answer, True, FONT_COLOR)
    paraula_rect = paraula.get_rect(center=(WIDTH/2, HEIGHT*2/3))
    mado.blit(paraula, paraula_rect)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
            elif event.key == pygame.K_RETURN:
                possible_answers = [pa for pa in TOTS[word]]
                if answer in possible_answers:
                    print("CORRECTE!")
                    all_words_catalan.remove(word)
                    word = all_words_catalan[rn(0,len(all_words_catalan)-1)]
                    answer = ""
                else:
                    print("INCORRECTE")
                    answer = ""
            elif event.key == pygame.K_BACKSPACE and answer != []:
                answer = answer[:-1]
        elif event.type == pygame.TEXTINPUT:
            answer += event.text


    pygame.display.flip()

pygame.quit()