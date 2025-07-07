import pygame

from code.Entity import Entity


class Explosion(Entity):
    def __init__(self, name: str, position: tuple):
        self.name = name
        self.frames = [
            pygame.image.load(f'assets/explosions/explosion{name}_{i}.png').convert_alpha()
            for i in range(9)
        ]
        self.frame_index = 0
        self.frame_delay = 5
        self.counter = 0
        self.surf = self.frames[0]
        self.rect = self.surf.get_rect(center=position)
        self.health = 1
        self.mask = pygame.mask.from_surface(self.surf)
        self.speed = 0
        self.damage = 0
        self.score = 0
        self.last_dmg = 'None'

    def move(self):
        self.counter += 1
        if self.counter >= self.frame_delay:
            self.counter = 0
            self.frame_index += 1
            if self.frame_index >= len(self.frames):
                self.health = 0
            else:
                self.surf = self.frames[self.frame_index]