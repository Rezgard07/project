from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

app = Ursina()

window.title = '3D Maze Game'
window.borderless = False
window.fullscreen = False
window.exit_button.visible = True
window.fps_counter.enabled = True

Sky()

sun = DirectionalLight()
sun.look_at(Vec3(1, -1, -1))

AmbientLight(color=color.rgba(100, 100, 100, 0.5))

maze = [
    "WWWWWWWWWWWWWW",
    "W   T     D  W",
    "W WWWWWW W W W",
    "W W S  W W W W",
    "W W K  W   J W",
    "W WWWW WWWW WW",
    "W    T      DW",
    "W WWWWWWWW W W",
    "W   D   S   WW",
    "W WWWWWWWW W W",
    "W  J   T   EW",
    "WWWWWWWWWWWWWW"
]

floor = Entity(
    model='plane',
    texture='white_cube',
    texture_scale=(20, 20),
    scale=(50, 1, 50),
    color=color.light_gray,
    collider='box'
)

ceiling = Entity(
    model='plane',
    scale=(50, 1, 50),
    rotation_x=180,
    y=5,
    color=color.gray
)

player = FirstPersonController()

player.position = (1, 1, 1)
player.gravity = 1
player.jump_height = 2
player.speed = 5

has_key = False

door_entities = []
key_entity = None

reset_traps = []
slow_traps = []
jump_traps = []

exit_zone = None

for z in range(len(maze)):
    for x in range(len(maze[z])):

        cell = maze[z][x]

        if cell == 'W':
            Entity(
                model='cube',
                texture='white_cube',
                color=color.azure,
                position=(x, 1, z),
                scale=(1, 2, 1),
                collider='box'
            )

        if cell == 'K':
            key_entity = Entity(
                model='cube',
                color=color.yellow,
                position=(x, 0.5, z),
                scale=0.4
            )

        if cell == 'D':
            door = Entity(
                model='cube',
                color=color.brown,
                position=(x, 1, z),
                scale=(1, 2, 0.2),
                collider='box'
            )

            door_entities.append(door)

        if cell == 'T':
            trap = Entity(
                model='cube',
                color=color.red,
                position=(x, -0.4, z),
                scale=(1, 0.2, 1),
                collider='box'
            )

            reset_traps.append(trap)

        if cell == 'S':
            trap = Entity(
                model='cube',
                color=color.blue,
                position=(x, 0.1, z),
                scale=(1, 0.2, 1),
                collider='box'
            )

            slow_traps.append(trap)

        if cell == 'J':
            trap = Entity(
                model='cube',
                color=color.yellow,
                position=(x, 0.1, z),
                scale=(1, 0.2, 1),
                collider='box'
            )

            jump_traps.append(trap)

        if cell == 'E':
            exit_zone = Entity(
                model='cube',
                color=color.green,
                position=(x, 0.2, z),
                scale=(1, 0.1, 1),
                collider='box'
            )

win_text = Text(
    text='YOU WIN!',
    origin=(0, 0),
    scale=3,
    color=color.green,
    enabled=False
)

key_sound = Audio('key.wav', autoplay=False)
door_sound = Audio('door.wav', autoplay=False)

def update():
    global has_key

    player.speed = 5
    player.jump_height = 2

    if key_entity and key_entity.enabled:
        key_entity.rotation_y += 100 * time.dt

    if key_entity and distance(player.position, key_entity.position) < 1:
        has_key = True
        key_entity.disable()
        key_sound.play()

    if has_key:

        for door in door_entities:

            if door.enabled and distance(player.position, door.position) < 1.5:
                door.disable()
                door_sound.play()

    for trap in reset_traps:

        if distance(player.position, trap.position) < 0.7:
            player.position = (1, 1, 1)

    for trap in slow_traps:

        if distance(player.position, trap.position) < 0.7:
            player.speed = 2

    for trap in jump_traps:

        if distance(player.position, trap.position) < 0.7:
            player.jump_height = 0

    if distance(player.position, exit_zone.position) < 1:
        win_text.enabled = True
        mouse.locked = False

PointLight(
    position=(5, 4, 5),
    color=color.white
)

app.run()