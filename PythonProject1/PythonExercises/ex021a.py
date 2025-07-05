# Resolução

import pygame
pygame.init()
pygame.mixer.music.load('mp3test.mp3')
pygame.mixer.music.play()
pygame.event.wait()

# aparentemente modelo não suportado na versão 3.12 do python