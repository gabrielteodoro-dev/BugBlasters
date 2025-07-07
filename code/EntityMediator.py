from code.Const import WIN_HEIGHT
from code.Enemy import Enemy
from code.EnemyShot import EnemyShot
from code.Entity import Entity
from code.Player import Player
from code.PlayerShot import PlayerShot

class EntityMediator:
    @staticmethod
    def __verify_collision_window(ent: Entity):
        if isinstance(ent, Enemy):
            if ent.rect.top > WIN_HEIGHT:
                ent.health = 0
        if isinstance(ent, PlayerShot):
            if ent.rect.bottom <= 0:
                ent.health = 0
        if isinstance(ent, EnemyShot):
            if ent.rect.top > WIN_HEIGHT:
                ent.health = 0

    @staticmethod
    def __give_score(enemy: Enemy, entity_list: list[Entity]):
        if enemy.last_dmg == 'Player1Shot':
            for ent in entity_list:
                if ent.name == 'Player1':
                    ent.score += enemy.score

    @staticmethod
    def __verify_collision_entity(ent1, ent2):
        valid_interaction = False
        if isinstance(ent1, Enemy) and isinstance(ent2, PlayerShot):
            valid_interaction = True
        elif isinstance(ent1, PlayerShot) and isinstance(ent2, Enemy):
            valid_interaction = True
        elif isinstance(ent1, Player) and isinstance(ent2, EnemyShot):
            valid_interaction = True
        elif isinstance(ent1, EnemyShot) and isinstance(ent2, Player):
            valid_interaction = True
        elif isinstance(ent1, PlayerShot) and isinstance(ent2, EnemyShot):
            valid_interaction = True
        elif isinstance(ent1, EnemyShot) and isinstance(ent2, PlayerShot):
            valid_interaction = True

        if valid_interaction == True:
            if ent1.rect.colliderect(ent2.rect):
                offset = (ent2.rect.x - ent1.rect.x, ent2.rect.y - ent1.rect.y)
                if ent1.mask.overlap(ent2.mask, offset):
                    ent1.health -= ent2.damage
                    ent2.health -= ent1.damage
                    ent1.last_dmg = ent2.name
                    ent2.last_dmg = ent1.name

    @staticmethod
    def verify_collision(entity_list: list[Entity]):
        for i in range(len(entity_list)):
            entity1 = entity_list[i]
            EntityMediator.__verify_collision_window(entity1)
            for j in range(i + 1, len(entity_list)):
                entity2 = entity_list[j]
                EntityMediator.__verify_collision_entity(entity1, entity2)

    @staticmethod
    def verify_health(entity_list: list[Entity]):
        to_remove = []
        for ent in entity_list:
            if ent.health <= 0:
                if isinstance(ent, Enemy):
                    EntityMediator.__give_score(ent, entity_list)
                    if getattr(ent, 'explosion_type', None):
                        from code.Explosion import Explosion
                        explosion = Explosion(name=ent.explosion_type, position=ent.rect.center)
                        entity_list.append(explosion)
                to_remove.append(ent)
        for ent in to_remove:
            entity_list.remove(ent)