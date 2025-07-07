from code.Const import ENTITY_SPEED
from code.Entity import Entity


class EnemyShot(Entity):

    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)
        self.rect = self.surf.get_rect(center=position)

    def move(self, ):
        self.rect.centery += ENTITY_SPEED[self.name]