from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

app = Ursina()

# Карта лабиринта: 1 - стена, 0 - проход
maze_map = [
    [1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,1,0,0,0,0,1],
    [1,0,1,0,1,0,1,1,0,1],
    [1,0,1,0,0,0,0,1,0,1],
    [1,0,1,1,1,1,0,1,0,1],
    [1,0,0,0,0,1,0,0,0,1],
    [1,1,1,1,0,1,1,1,0,1],
    [1,0,0,0,0,0,0,1,0,1],
    [1,0,1,1,1,1,0,0,0,1],
    [1,1,1,1,1,1,1,1,1,1],
]

# Создание пола
ground = Entity(model='plane', collider='box', scale=10, texture='white_cube', texture_scale=(10,10), color=color.gray)

# Генерация стен на основе карты
for z, row in enumerate(maze_map):
    for x, val in enumerate(row):
        if val == 1:
            Entity(
                model='cube',
                collider='box',
                position=(x - 5, 0.5, z - 5), # Смещение для центровки
                texture='brick',
                color=color.orange
            )

# Игрок (вид от первого лица)
player = FirstPersonController()
player.cursor.visible = False
player.position = (1, 1, 1) # Начальная точка

# Добавляем небо
Sky()

def input(key):
    if key == 'escape':
        quit()

app.run()

