import pygame

# C
C_WHITE = (255, 255, 255)
C_ROXO = (204, 0, 255)
C_AZUL_ESCURO = (43, 0, 255)

# E
EVENT_ENEMY = pygame.USEREVENT + 1

EVENT_TIMEOUT = pygame.USEREVENT + 2

ENTITY_SPEED = {
    'Level1Bg0': 0,
    'Level1Bg1': 1,
    'Level1Bg2': 2,
    'Player1': 5,
    'Player1Shot': 5,
    'Enemy1': 2,
    'Enemy1Shot': 5,
    'Enemy2': 2,
    'Enemy2Shot': 5,
}

ENTITY_HEALTH = {
    'Level1Bg0': 999,
    'Level1Bg1': 999,
    'Level1Bg2': 999,
    'Level1Bg3': 999,
    'Level1Bg4': 999,
    'Level1Bg5': 999,
    'Level1Bg6': 999,
    'Player1': 300,
    'Player1Shot': 1,
    'Enemy1': 30,
    'Enemy1Shot': 1,
    'Enemy2': 40,
    'Enemy2Shot': 1,
}

ENTITY_DAMAGE = {
    'Level1Bg0': 0,
    'Level1Bg1': 0,
    'Level1Bg2': 0,
    'Level1Bg3': 0,
    'Level1Bg4': 0,
    'Level1Bg5': 0,
    'Level1Bg6': 0,
    'Player1': 1,
    'Player1Shot': 10,
    'Enemy1': 1,
    'Enemy1Shot': 10,
    'Enemy2': 1,
    'Enemy2Shot': 15,
}

ENTITY_SCORE = {
    'Level1Bg0': 0,
    'Level1Bg1': 0,
    'Level1Bg2': 0,
    'Level1Bg3': 0,
    'Level1Bg4': 0,
    'Level1Bg5': 0,
    'Level1Bg6': 0,
    'Player1': 0,
    'Player1Shot': 0,
    'Enemy1': 100,
    'Enemy1Shot': 0,
    'Enemy2': 125,
    'Enemy2Shot': 0,
}

ENTITY_SHOT_DELAY = {
    'Player1': 20,
    'Enemy1': 85,
    'Enemy2': 85,
}

# M
MENU_OPTION = ('NEW GAME',
               'SCORE',
               'EXIT')

# P
PLAYER_KEY_UP = pygame.K_UP
PLAYER_KEY_DOWN = pygame.K_DOWN
PLAYER_KEY_LEFT = pygame.K_LEFT
PLAYER_KEY_RIGHT = pygame.K_RIGHT
PLAYER_KEY_SHOOT = pygame.K_SPACE

# S
SPAWN_TIME = 1500

# T
TIMEOUT_STEP = 100
TIMEOUT_LEVEL = 120000

# W
WIN_WIDTH = 540
WIN_HEIGHT = 960

# S
SCORE_POS = {'Title': (WIN_WIDTH / 2, WIN_HEIGHT / 2 - 150),
             'EnterName': (WIN_WIDTH / 2, WIN_HEIGHT / 2 - 110),
             'Label': (WIN_WIDTH / 2, WIN_HEIGHT / 2 - 100),
             'Name': (WIN_WIDTH / 2, WIN_HEIGHT / 2 - 60),
             0: (WIN_WIDTH / 2, WIN_HEIGHT / 2 - 50),
             1: (WIN_WIDTH / 2, WIN_HEIGHT / 2 - 20),
             2: (WIN_WIDTH / 2, WIN_HEIGHT / 2 + 10),
             3: (WIN_WIDTH / 2, WIN_HEIGHT / 2 + 40),
             4: (WIN_WIDTH / 2, WIN_HEIGHT / 2 + 70),
             5: (WIN_WIDTH / 2, WIN_HEIGHT / 2 + 110),
             }
