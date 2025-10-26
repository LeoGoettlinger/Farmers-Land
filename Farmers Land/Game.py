import pyglet , arcade, random
pyglet.options["osx_alt_loop"] = True

class FarmersLand(arcade.Window):
    def __init__(self):
        super().__init__(800, 600, "Farmers Land Beta 0.1")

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

        self.solid_liste = [self.szene.get_sprite_list("Solid"), self.szene.get_sprite_list("Tile Layer 1"), self.szene.get_sprite_list("Deko")]

        self.physik_engine = arcade.PhysicsEngineSimple(self.spielfigur, self.solid_liste)

        self.timer = 0

        self.hake = self.szene.get_sprite_list("Hake")

        self.hake_have = False

        self.item_tisch_hacke = self.szene.get_sprite_list("Item Tisch Sense")

        self.item_tisch_sichel = self.szene.get_sprite_list("Item Tisch Sichel")

        self.item_tisch_sword = self.szene.get_sprite_list("Item Tisch Schwert")

        self.level_1 = True

        self.level_2 = False

        self.level_3 = False

        self.level_4 = False

        self.level_5 = False

        self.level_6 = False

        self.level_7 = False

        self.level_8 = False

        self.level_9 = False

        self.level_10 = False

        self.level_11 = False

    def on_key_press(self, symbol, modifiers):
        if symbol == arcade.key.UP or symbol == arcade.key.W:
            self.spieler.change_y = 3
        elif symbol == arcade.key.LEFT or symbol == arcade.key.A:
            self.spieler.change_x = -3
        elif symbol == arcade.key.DOWN or symbol == arcade.key.S:
            self.spieler.change_y = -3
        elif symbol == arcade.key.RIGHT or symbol == arcade.key.D:
            self.spieler.change_x = 3
        elif symbol == arcade.key.R:
            self.setup()
        elif symbol == arcade.key.Q:
            arcade.exit()
        elif symbol == arcade.key.F:
            if self.hintergrundmusik.playing:
                arcade.stop_sound(self.hintergrundmusik)
                arcade.play_sound(self.axel_f_musik)
            else:
                arcade.stop_sound(self.axel_f_musik)
                arcade.play_sound(self.hintergrundmusik)
        #elif symbol == arcade.key.X:
        #    self.Tor.kill()
        elif symbol == arcade.key.C:
            self.circle_outline_kill = True
        elif symbol == arcade.key.M:
            if self.hintergrundmusik.playing:
                arcade.stop_sound(self.hintergrundmusik)
            else:
                self.hintergrundmusik.play()
        elif symbol == arcade.key.L:
            self.gestorben = True
        #    self.tot = True
        #elif symbol == arcade.key.G:
        #    self.gewonnen = True
        #elif symbol == arcade.key.Y:
        #    self.geist_scharf_stopp = True 
        #elif symbol == arcade.key.V:
        #    self.geist_collision_stopp = True
        elif symbol == arcade.key.KEY_2:
            self.verbleibende_zeit = 100

    def on_key_release(self, symbol, modifiers):
        if symbol == arcade.key.UP or symbol == arcade.key.W or symbol == arcade.key.DOWN or symbol == arcade.key.S:
            self.spieler.change_y = 0
        elif symbol == arcade.key.LEFT or symbol == arcade.key.A or symbol == arcade.key.RIGHT or symbol == arcade.key.D:
            self.spieler.change_x = 0

    def on_update(self, delta_time):
    
        self.physik_engine.update()
    

        self.timer -= delta_time

        if arcade.check_for_collision_with_list(self.spielfigur, self.hake):
            self.hake.kill()
            self.hake_have = True
        
        if arcade.check_for_collision_with_list(self.spielfigur, self.item_tisch) and self.hake_hake == True:
            self.hake_have = False
         
    def on_draw(self):
        self.clear()
        self.szene.draw()
        self.spielfigur.draw()

F = FarmersLand()
arcade.run()