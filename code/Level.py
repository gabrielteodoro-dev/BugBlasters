#!/usr/bin/python
# -*- coding: utf-8 -*-
import random
import sys

import pygame.display
from pygame import Surface, Rect
from pygame.font import Font

from code.Const import C_WHITE, WIN_HEIGHT, EVENT_ENEMY, SPAWN_TIME, WIN_WIDTH, \
    EVENT_TIMEOUT, TIMEOUT_STEP, TIMEOUT_LEVEL
from code.Enemy import Enemy
from code.Entity import Entity
from code.EntityFactory import EntityFactory
from code.EntityMediator import EntityMediator
from code.Player import Player


class Level:
    def __init__(self, window: Surface, name: str, game_mode: str, player_score: int):

        self.timeout = TIMEOUT_LEVEL
        self.window = window
        self.name = name
        self.game_mode = game_mode
        self.entity_list: list[Entity] = []
        self.entity_list.extend(EntityFactory.get_entity(self.name + 'Bg'))
        player = EntityFactory.get_entity('Player1')
        player.score = player_score
        self.entity_list.append(player)
        pygame.time.set_timer(EVENT_ENEMY, SPAWN_TIME)
        pygame.time.set_timer(EVENT_TIMEOUT, TIMEOUT_STEP)

    def run(self, player_score: int):
        pygame.mixer_music.load(f'./assets/{self.name}.mp3')
        pygame.mixer_music.set_volume(0.1)
        pygame.mixer_music.play(-1)
        clock = pygame.time.Clock()
        while True:
            pressed_key = pygame.key.get_pressed()
            clock.tick(60)
            for ent in self.entity_list:
                shot = None
                if isinstance(ent, Player):
                    ent.move(pressed_key)
                    shot = ent.shoot(pressed_key)
                else:
                    ent.move()
                    if isinstance(ent, Enemy):
                        shot = ent.shoot()

                if shot is not None:
                    player_index = self.entity_list.index(ent)
                    self.entity_list.insert(player_index, shot)

            for ent in self.entity_list:
                self.window.blit(source=ent.surf, dest=ent.rect)
                if ent.name == 'Player1':
                    self.level_text(24, f'Health: {ent.health}', C_WHITE,
                                    (50, 10))
                    self.level_text(24, f'Score: {ent.score}', C_WHITE,
                                    (WIN_WIDTH - 170, 10))

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == EVENT_ENEMY:
                    choice = random.choice(('Enemy1', 'Enemy2'))
                    self.entity_list.append(EntityFactory.get_entity(choice))
                if event.type == EVENT_TIMEOUT:
                    self.timeout -= TIMEOUT_STEP
                    if self.timeout == 0:
                        for ent in self.entity_list:
                            if isinstance(ent, Player) and ent.name == 'Player1':
                                return {'score': ent.score, 'won': True}

                found_player = False
                for ent in self.entity_list:
                    if isinstance(ent, Player):
                        found_player = True
                        player_score = ent.score
                if not found_player:
                    return {'score': player_score, 'won': False}

            # Printed texts
            self.level_text(14, f'fps: {clock.get_fps() :.0f}', C_WHITE, (10, WIN_HEIGHT - 25))
            minutos = self.timeout // 60000
            segundos = (self.timeout % 60000) // 1000
            self.level_text(14, f'Timeout: {minutos}:{segundos:02d}', C_WHITE, (WIN_WIDTH - 100, WIN_HEIGHT - 25))
            pygame.display.flip()
            # collisions
            EntityMediator.verify_collision(entity_list=self.entity_list)
            EntityMediator.verify_health(entity_list=self.entity_list)

    def level_text(self, text_size: int, text: str, text_color: tuple, text_pos: tuple):
        text_font: Font = pygame.font.Font("fonts/LuckiestGuy-Regular.ttf", size=text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_rect: Rect = text_surf.get_rect(left=text_pos[0], top=text_pos[1])
        self.window.blit(source=text_surf, dest=text_rect)
