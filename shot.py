from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import random

app = Ursina()

# Текстуры и настройки
window.fps_counter.enabled = True
window.exit_button.visible = False

# Окружение
Entity(model='plane', collider='box', scale=64, texture='grass', texture_scale=(64,64))
Sky()

# Список врагов
enemies = []

def create_enemy():
    # Создаем врага в случайном месте
    enemy = Entity(
        model='cube',
        color=color.red,
        scale=(1, 2, 1),
        position=(random.uniform(-20, 20), 1, random.uniform(-20, 20)),
        collider='box',
        name='enemy'
    )
    enemies.append(enemy)

# Создаем 10 врагов при старте
for i in range(10):
    create_enemy()

# Игрок
player = FirstPersonController()

# Оружие (прикреплено к камере игрока)
gun = Entity(
    model='cube',
    parent=camera.ui,
    scale=(0.3, 0.2, 0.8),
    position=(0.5, -0.4, 0.5),
    rotation=(10, -10, 0),
    color=color.dark_gray,
    on_cooldown=False
)

def reset_gun():
    gun.on_cooldown = False

def input(key):
    # Стрельба на левую кнопку мыши
    if key == 'left mouse down':
        shoot()

def shoot():
    if not gun.on_cooldown:
        gun.on_cooldown = True
        # Эффект отдачи (визуальный)
        gun.animate_position((0.5, -0.3, 0.4), duration=0.1, curve=curve.linear)
        gun.animate_position((0.5, -0.4, 0.5), duration=0.1, delay=0.1)
        
        # Звук выстрела (если есть файл)
        # Audio('gunshot.wav') 
        
        # Проверка попадания
        if mouse.hovered_entity and mouse.hovered_entity.name == 'enemy':
            destroy(mouse.hovered_entity)
            enemies.remove(mouse.hovered_entity)
            create_enemy() # Создаем нового вместо убитого
            
        # Кулдаун стрельбы
        invoke(reset_gun, delay=0.2)

def update():
    # Заставляем врагов немного двигаться или смотреть на игрока (опционально)
    for enemy in enemies:
        enemy.look_at(player.position)

app.run()
