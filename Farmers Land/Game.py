#
# COPYING THIS CODE IS FORBIDDEN!
# © Copyright Leo Göttlinger(aka. SampleCraft) 2025-2026
# -S-C- aka. SampleCraft
# Code by: SampleCraft
# Map by: Benjamin Hodzic, SampleCraft
#

import pyglet , arcade, random
pyglet.options["osx_alt_loop"] = True

class FarmersLand(arcade.Window):
    def __init__(self):
        super().__init__(1180, 850, "Farmers Land Beta 0.1")

        arcade.set_background_color(arcade.color.GO_GREEN)

        self.tile_map = arcade.load_tilemap("Map1.tmx", use_spatial_hash=True)

        self.szene = arcade.Scene.from_tilemap(self.tile_map)

        self.spielerliste = arcade.SpriteList()

        self.spielfigur = arcade.Sprite("1_idle.png", 1)
        self.spielfigur.center_x = 100
        self.spielfigur.center_y = 700
        self.szene.add_sprite("Spielfigur", self.spielfigur)
        self.spielerliste.append(self.spielfigur)

        self.kamera = arcade.camera.Camera2D()

        self.solid_liste = [self.szene.get_sprite_list("Solid"),self.szene.get_sprite_list("Tile Layer 1"), self.szene.get_sprite_list("Deko"), self.szene.get_sprite_list("Npc Haus"), self.szene.get_sprite_list("Mine"), self.szene.get_sprite_list("Wasser"), self.szene.get_sprite_list("NPC"), self.szene.get_sprite_list("Wald"), self.szene.get_sprite_list("Tiere_Zaun"), self.szene.get_sprite_list("Pfeiler")]

        self.physik_engine = arcade.PhysicsEngineSimple(self.spielfigur, self.solid_liste)

        self.timer = 0

        self.hake = self.szene.get_sprite_list("Hake")

        self.sword = self.szene.get_sprite_list("Schwert")

        self.sichel = self.szene.get_sprite_list("Sichel")

        self.hake_have = False

        self.sichel_have = False

        self.sword_have = False

        self.item_tisch_hake_have = True

        self.item_tisch_sichel_have = True

        self.item_tisch_sword_have = True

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

        self.aufnahme = False

        self.ablage = False

#
# COPYING THIS CODE IS FORBIDDEN!
# © Copyright Leo Göttlinger(aka. SampleCraft) 2025-2026
# -S-C- aka. SampleCraft
# Code by: SampleCraft
# Map by: Benjamin Hodzic, SampleCraft
#

    def on_key_press(self, symbol, modifiers):
        if symbol == arcade.key.UP or symbol == arcade.key.W:
            self.spielfigur.change_y = 3
        elif symbol == arcade.key.LEFT or symbol == arcade.key.A:
            self.spielfigur.change_x = -3
        elif symbol == arcade.key.DOWN or symbol == arcade.key.S:
            self.spielfigur.change_y = -3
        elif symbol == arcade.key.RIGHT or symbol == arcade.key.D:
            self.spielfigur.change_x = 3
        elif symbol == arcade.key.Q:
            arcade.exit()
        elif symbol == arcade.key.L:
            self.gestorben = True
        elif symbol == arcade.key.E:
            self.aufnahme = True
        elif symbol == arcade.key.R:
            self.ablage = True

#
# COPYING THIS CODE IS FORBIDDEN!
# © Copyright Leo Göttlinger(aka. SampleCraft) 2025-2026
# -S-C- aka. SampleCraft
# Code by: SampleCraft
# Map by: Benjamin Hodzic, SampleCraft
#

    def on_key_release(self, symbol, modifiers):
        if symbol == arcade.key.UP or symbol == arcade.key.W or symbol == arcade.key.DOWN or symbol == arcade.key.S:
            self.spielfigur.change_y = 0
        elif symbol == arcade.key.LEFT or symbol == arcade.key.A or symbol == arcade.key.RIGHT or symbol == arcade.key.D:
            self.spielfigur.change_x = 0
        elif symbol == arcade.key.E:
            self.aufnahme = False
        elif symbol == arcade.key.R:
            self.ablage = False

#
# © Copyright Leo Göttlinger(aka. SampleCraft) 2025-2026
# -S-C- aka. SampleCraft
# Code by: SampleCraft
# Map by: Benjamin Hodzic, SampleCraft
#

    def on_update(self, delta_time):

        self.kamera.position = (self.spielfigur.center_x, self.spielfigur.center_y)
    
        self.physik_engine.update()

        self.timer -= delta_time

        if arcade.check_for_collision_with_list(self.spielfigur, self.hake):
            for hak in arcade.check_for_collision_with_list(self.spielfigur, self.hake):
                self.hak_have = True
            hak.kill()
            arcade.draw_text("Hake aufgenommen", self.spielfigur.center_x - 40, self.spielfigur.center_y + 20, arcade.color.WHITE, 12)

        if arcade.check_for_collision_with_list(self.spielfigur, self.sichel):
            for sichl in arcade.check_for_collision_with_list(self.spielfigur, self.sichel):
                self.sichel_have = True
            sichl.kill()
            arcade.draw_text("Sichel aufgenommen", self.spielfigur.center_x - 40, self.spielfigur.center_y + 20, arcade.color.WHITE, 12)
        
        if arcade.check_for_collision_with_list(self.spielfigur, self.sword):
            for schwert in arcade.check_for_collision_with_list(self.spielfigur, self.sword):
                self.sword_have = True
            schwert.kill()
            arcade.draw_text("Schwert aufgenommen", self.spielfigur.center_x - 40, self.spielfigur.center_y + 20, arcade.color.WHITE, 12)
        
        if arcade.check_for_collision_with_list(self.spielfigur, self.item_tisch_hacke) and self.hake_have == True and self.ablage == True and self.item_tisch_hake_have == False:
            self.hake_have = False
            self.item_tisch_hake_have = True
            self.ablage = False
            arcade.draw_text("Hake abgelegt", self.spielfigur.center_x - 40, self.spielfigur.center_y + 20, arcade.color.WHITE, 12)

        if arcade.check_for_collision_with_list(self.spielfigur, self.item_tisch_sichel) and self.sichel_have == True and self.ablage == True and self.item_tisch_sichel_have == False:
            self.sichel_have = False
            self.item_tisch_sichel_have = True
            self.ablage = False
            arcade.draw_text("Sichel abgelegt", self.spielfigur.center_x - 40, self.spielfigur.center_y + 20, arcade.color.WHITE, 12)

        if arcade.check_for_collision_with_list(self.spielfigur, self.item_tisch_sword) and self.sword_have == True and self.ablage == True and self.item_tisch_sword_have == False:
            self.sword_have = False
            self.item_tisch_sword_have = True
            self.ablage = False
            arcade.draw_text("Schwert abgelegt", self.spielfigur.center_x - 40, self.spielfigur.center_y + 20, arcade.color.WHITE, 12)
        
        if arcade.check_for_collision_with_list(self.spielfigur, self.item_tisch_hacke) and self.hake_have == False and self.item_tisch_hake_have == True and self.aufnahme == True:
            self.hake_have = True
            self.item_tisch_hake_have = False
            self.aufnahme = False
            arcade.draw_text("Hake aufgenommen", self.spielfigur.center_x - 40, self.spielfigur.center_y + 20, arcade.color.WHITE, 12)

        if arcade.check_for_collision_with_list(self.spielfigur, self.item_tisch_sichel) and self.sichel_have == False and self.item_tisch_sichel_have == True and self.aufnahme == True:
            self.sichel_have = True
            self.item_tisch_sichel_have = False
            self.aufnahme = False
            arcade.draw_text("Sichel aufgenommen", self.spielfigur.center_x - 40, self.spielfigur.center_y + 20, arcade.color.WHITE, 12)

        if arcade.check_for_collision_with_list(self.spielfigur, self.item_tisch_sword) and self.sword_have == False and self.item_tisch_sword_have == True and self.aufnahme == True:
            self.sword_have = True
            self.item_tisch_sword_have = False
            self.aufnahme = False
            arcade.draw_text("Schwert aufgenommen", self.spielfigur.center_x - 40, self.spielfigur.center_y + 20, arcade.color.WHITE, 12)
        
        if arcade.check_for_collision_with_list(self.spielfigur, self.item_tisch_hacke) and self.hake_have == True and self.item_tisch_hake_have == True and self.ablage == True:
            self.ablage = False
            arcade.draw_text("Hake kann nicht abgelegt werden da schon eine Hacke gelagert wird", self.spielfigur.center_x - 40, self.spielfigur.center_y + 20, arcade.color.WHITE, 12)

        if arcade.check_for_collision_with_list(self.spielfigur, self.item_tisch_sichel) and self.sichel_have == True and self.item_tisch_sichel_have == True and self.ablage == True:
            self.ablage = False
            arcade.draw_text("Sichel kann nicht abgelegt werden da schon eine Sichel gelagert wird", self.spielfigur.center_x - 40, self.spielfigur.center_y + 20, arcade.color.WHITE, 12)

        if arcade.check_for_collision_with_list(self.spielfigur, self.item_tisch_sword) and self.sword_have == True and self.item_tisch_sword_have == True and self.ablage == True:
            self.ablage = False
            arcade.draw_text("Schwert kann nicht abgelegt werden da schon ein Schwert gelagert wird", self.spielfigur.center_x - 40, self.spielfigur.center_y + 20, arcade.color.WHITE, 12)

        if arcade.check_for_collision_with_list(self.spielfigur, self.item_tisch_hacke) and self.hake_have == True and self.item_tisch_hake_have == True and self.aufnahme == True:
            self.aufnahme = False
            arcade.draw_text("Hake kann nicht aufgenommen werden da du schon eine Hacke bei dir hast", self.spielfigur.center_x - 40, self.spielfigur.center_y + 20, arcade.color.WHITE, 12)

        if arcade.check_for_collision_with_list(self.spielfigur, self.item_tisch_sichel) and self.sichel_have == True and self.item_tisch_sichel_have == True and self.aufnahme == True:
            self.aufnahme = False
            arcade.draw_text("Sichel kann nicht aufgenommen werden da du schon eine Sichel bei dir hast", self.spielfigur.center_x - 40, self.spielfigur.center_y + 20, arcade.color.WHITE, 12)

        if arcade.check_for_collision_with_list(self.spielfigur, self.item_tisch_sword) and self.sword_have == True and self.item_tisch_sword_have == True and self.aufnaheme == True:
            self.aufnahme = False
            arcade.draw_text("Schwert kann nicht aufgenommen werden da du schon ein Schwert bei dir hast", self.spielfigur.center_x - 40, self.spielfigur.center_y + 20, arcade.color.WHITE, 12)
        
        if arcade.check_for_collision_with_list(self.spielfigur, self.item_tisch_hacke) and self.aufnahme == True and self.hake_have == False and self.item_tisch_hake_have == False:
            self.aufnahme = False
            arcade.draw_text("Keine Hake zum aufnehmen vorhanden", self.spielfigur.center_x - 40, self.spielfigur.center_y + 20, arcade.color.WHITE, 12)
        
        if arcade.check_for_collision_with_list(self.spielfigur, self.item_tisch_sichel) and self.aufnahme == True and self.sichel_have == False and self.item_tisch_sichel_have == False:
            self.aufnahme = False
            arcade.draw_text("Keine Sichel zum aufnehmen vorhanden", self.spielfigur.center_x - 40, self.spielfigur.center_y + 20, arcade.color.WHITE, 12)
        
        if arcade.check_for_collision_with_list(self.spielfigur, self.item_tisch_sword) and self.aufnahme == True and self.sword_have == False and self.item_tisch_sword_have == False:
            self.aufnahme = False
            arcade.draw_text("Kein Schwert zum aufnehmen vorhanden", self.spielfigur.center_x - 40, self.spielfigur.center_y + 20, arcade.color.WHITE, 12)

#
# COPYING THIS CODE IS FORBIDDEN!
# © Copyright Leo Göttlinger(aka. SampleCraft) 2025-2026
# -S-C- aka. SampleCraft
# Code by: SampleCraft
# Map by: Benjamin Hodzic, SampleCraft
#
         
    def on_draw(self):
        self.kamera.use()
        self.clear()
        self.szene.draw()
        
#
# COPYING THIS CODE IS FORBIDDEN!
# © Copyright Leo Göttlinger(aka. SampleCraft) 2025-2026
# -S-C- aka. SampleCraft
# Code by: SampleCraft
# Map by: Benjamin Hodzic, SampleCraft
#

f = FarmersLand()
arcade.run()

#
# COPYING THIS CODE IS FORBIDDEN!
# © Copyright Leo Göttlinger(aka. SampleCraft) 2025-2026
# -S-C- aka. SampleCraft
# Code by: SampleCraft
# Map by: Benjamin Hodzic, SampleCraft
#