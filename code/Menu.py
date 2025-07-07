#!/usr/bin/python
# -*- coding: utf-8 -*-

import pygame.image
from pygame import Surface, Rect
from pygame.font import Font

from code.Const import WIN_WIDTH, MENU_OPTION, C_ROXO, WIN_HEIGHT, C_AZUL_ESCURO


class Menu:
    def __init__(self, window):
        self.window = window
        self.surf = pygame.image.load('./assets/MenuBg.png').convert_alpha()
        self.rect = self.surf.get_rect(left=0, top=0)
        self.title_bug_img = pygame.image.load('assets/MenuText0.png').convert_alpha()
        self.title_blasters_img = pygame.image.load('assets/MenuText1.png').convert_alpha()

    def run(self):
        menu_option = 0
        pygame.mixer.music.load('./assets/Menu.mp3')
        pygame.mixer_music.set_volume(0.3)
        pygame.mixer_music.play(-1)

        while True:
            self.window.blit(source=self.surf, dest=self.rect)

            bug_rect = self.title_bug_img.get_rect(center=(WIN_WIDTH / 2, WIN_HEIGHT / 2 - 150))
            self.window.blit(self.title_bug_img, bug_rect)

            blasters_rect = self.title_blasters_img.get_rect(center=(WIN_WIDTH / 2, WIN_HEIGHT / 2 - 70))
            self.window.blit(self.title_blasters_img, blasters_rect)

            for i in range(len(MENU_OPTION)):
                if i == menu_option:
                    self.menu_text(56, MENU_OPTION[i], C_AZUL_ESCURO, ((WIN_WIDTH / 2), (WIN_HEIGHT / 2 + 40) + 60 * i))
                else:
                    self.menu_text(56, MENU_OPTION[i], C_ROXO, ((WIN_WIDTH / 2), (WIN_HEIGHT / 2 + 45) + 60 * i))

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN:
                        if menu_option >= len(MENU_OPTION) - 1:
                            menu_option = 0
                        else:
                            menu_option += 1
                    if event.key == pygame.K_UP:
                        if menu_option == 0:
                            menu_option = len(MENU_OPTION) - 1
                        else:
                            menu_option -= 1
                    if event.key == pygame.K_RETURN:
                        return MENU_OPTION[menu_option]

    def menu_text(self, text_size: int, text: str, text_color: tuple, text_center_pos: tuple):
        text_font: Font = pygame.font.Font("fonts/LuckiestGuy-Regular.ttf", size=text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_rect: Rect = text_surf.get_rect(center=text_center_pos)
        self.window.blit(source=text_surf, dest=text_rect)