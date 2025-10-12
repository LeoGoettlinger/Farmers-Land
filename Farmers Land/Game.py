import pyglet
pyglet.options["osx_alt_loop"] = True

import arcade, random

class Plattformer(arcade.Window):
    def __init__(self):
        super().__init__(800, 600, "Its a Prank! Jump and Run")

        arcade.set_background_color(arcade.color.AIR_FORCE_BLUE)

        self.tile_map = arcade.load_tilemap("Map1.tmx", use_spatial_hash=True)

        self.szene = arcade.Scene.from_tilemap(self.tile_map)

        #Hintergrund = arcade.Sprite("min.png")
        #Hintergrund.center_x = 20
        #Hintergrund.center_y = 10
        self.spielerliste = arcade.SpriteList()

        self.spielfigur = arcade.Sprite("creeper.png", 0.04)
        self.spielfigur.center_x = 20
        self.spielfigur.center_y = 308
        self.szene.add_sprite("Spielfigur", self.spielfigur)
        self.spielerliste.append(self.spielfigur)