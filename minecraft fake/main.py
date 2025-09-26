from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

app = Ursina()
player = FirstPersonController(position=(10,10,10))

textures = {
    1: load_texture("Assets/Textures/Grass.png"),
    2: load_texture("Assets/Textures/Dirt.png"),
    3: load_texture("Assets/Textures/Brick.png"),
    4: load_texture("Assets/Textures/Stone.png"),
    5: load_texture("Assets/Textures/Wood.png")
}

sky_bg = load_texture("Assets/Textures/Sky.png")
punch_sound = Audio("Assets/SFX/Build_Sound.wav", loop=False, autoplay=False)
block_pick = 1
class Block(Entity):
    def __init__(self, position=(0,0,0), texture=textures[1], breakable=True):
        super().__init__(
            parent=scene,
            position=position,
            model="Assets/Models/Block.obj",
            origin_y=0.5,
            texture=texture,
            collider="box",
            highlight_color=color.light_gray,
            scale=0.5
        )
        self.breakable = breakable



    def input(self, key):
        if self.hovered:
            if key == "left mouse down":
                punch_sound.play()
                new_block = Block(position=self.position + mouse.normal, texture=textures[block_pick])
                
            elif key == "right mouse down" and self.breakable:
                punch_sound.play()
                destroy(self)

class Sky(Entity):
    def __init__(self):
        super().__init__(
            parent=scene,
            model="sphere",
            texture=sky_bg,
            scale=150,
            double_sided=True
        )

class Tree(Entity):
    def __init__(self, position=(0,0,0)):
        super().__init__(
            parent=scene,
            position=position,
            model="Assets/Models/Lowpoly_tree_sample.obj",
            scale=(0.35,0.6,0.35),
            collider="mesh"
        )   
    def input(self, key):                
        if key == "right mouse down":
            punch_sound.play()
            destroy(self)



# Make Terrain
def generate_terrain():
    height = 5
    for z in range(20):
        for x in range(20):
            for y in range(height):
                if y == height - 1:
                    Block(position=(x,y,z), texture=textures[1])
                elif y >= height - 3:
                    Block(position=(x,y,z), texture=textures[2])
                else:
                    Block(position=(x,y,z), texture=textures[4])
            Block(position=(x,-1,z), texture=textures[1], breakable=False)

def generate_tree(breakable=True):
    for i in range(1,4):
        Tree(position=(random.randint(1,19),4.5,random.randint(1,19)))



def update():
    global block_pick
    for i in range(1,6):
        if held_keys[str(i)]:
            block_pick = i
            break

    if held_keys["escape"]:
        application.quit()
    if player.y < -10:
        player.position = (10, 30, 10)


generate_terrain()
generate_tree()
sky = Sky()
if __name__ == "__main__":
    app.run()