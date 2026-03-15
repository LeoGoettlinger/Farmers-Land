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

        self.feld_nachpflanzen = False

        self.feld_ernten = False

        # Geld System
        self.geld = 100

        # Inventar System
        self.inventar = {
            "Weizen": 0,
            "Mais": 0,
            "Karotten": 0,
            "Tomaten": 0
        }

        # Ernte-Message
        self.nachricht = ""
        self.nachricht_timer = 0

        # Crop Wachstums-Tracking (Tile-Position: Wachstumsstufe 0-4)
        self.crop_zustaende = {}

        # Ackerland Sprite Liste
        self.ackerland_liste = self.szene.get_sprite_list("Ackerland")

        # Crops Sprite Liste
        self.crops_liste = self.szene.get_sprite_list("Crops")

        # Verkaufsstelle (wird in on_update geprüft)
        self.verkaufsstelle = None

        # Verkaufen
        self.verkaufen = False

        # UI Kamera für HUD
        self.ui_kamera = arcade.camera.Camera2D()

        print("------------------------------------------------")
        print("Farmers Land Beta 0.1 Setup gestartet!")
        print("------------------------------------------------")
        print("SETUP ASSISTENT:")
        print("------------------------------------------------")
        print("Willkommen zu Farmers Land!")
        print("------------------------------------------------")
        print("Info:")
        print("Code by SampleCraft")
        print("Map by Benjamin Hodzic, SampleCraft")
        print("------------------------------------------------")
        print("Copyright Info:")
        print("Dieses Spiel und der gesamte Code ist urheberrechtlich geschützt!")
        print("Jegliche Vervielfältigung, Verbreitung oder sonstige Nutzung ist ohne ausdrückliche Genehmigung des Urhebers verboten!")
        print("© Copyright Leo Göttlinger(aka. SampleCraft) 2025-2026")
        print("-S-C- aka. SampleCraft")
        print("Code by: SampleCraft")
        print("Map by: Benjamin Hodzic, SampleCraft")
        print("COPYING THIS CODE IS FORBIDDEN!")
        print("------------------------------------------------")
        print("Steuerung:")
        print("Bewegung: Pfeiltasten oder WASD")
        print("Feld nachpflanzen: Leertaste")
        print("Feld ernten: J")
        print("Spiel beenden: Q")
        print("Item aufnehmen: E")
        print("Item ablegen: T")
        print("Spiel neu starten: R")
        print("------------------------------------------------")
        print("Viel Spaß beim spielen!")
        print("------------------------------------------------")
        print("AGBs und Bedingungen:")
        print("")
        print("Durch das starten des Spiels akzeptierst du die Copyright Bedingungen und die Nutzungsbedingungen und folgenden Bedingungen!:")
        print("Ich bestätige das ich Sicherheits Lücken oder sonstige Fehler im Spiel nicht ausnutzen werde und diese dem Entwickler melden werde!")
        print("Ich bestätige das ich den Code oder den GESAMTEN ORDNER davon(Tile-Map inbegriffen) nicht kopieren, verbreiten sondern nur so wie gedacht nutzen werde außer ich habe eine ausdrückliche Genehmigung des Urhebers!")
        print("Ich bestätige das ich das Spiel nur für den privaten Gebrauch nutze und nicht für kommerzielle Zwecke ohne eine ausdrückliche Genehmigung des Urhebers!")
        print("Ich bestätige das ich keine Cheats, Hacks, Mods oder sonstige Veränderungen am Spiel vornehme die das Spielerlebnis verändern oder verbessern!")
        print("Ich bestätige das ich keine Inhalte aus dem Spiel extrahiere/kopiere um diese anderweitig zu nutzen!")
        print("Ich bestätige das ich keine Inhalte aus dem Spiel für eigene Projekte nutze ohne eine ausdrückliche Genehmigung des Urhebers!")
        print("Ich bestätige auch, dass ich keine Inhalte aus dem Spiel hochlade, veröffentliche oder anderweitig verbreite ohne eine ausdrückliche Genehmigung des Urhebers!")
        print("Ich bestätige zudem das ich an dem Code/Der Tile-Map oder generell am Spiel/ an einem Part des Spiels nicht´s ohne ausdrückliche Genehmigung des Urhebers ändere, modifiziere oder sonstige Versuche unternehme um das Spiel zu verändern!")
        print("Ich bestätige das ich das Spiel nicht dekompiliere, reverse engineere oder sonstige Versuche unternehme um an den Quellcode zu kommen!")
        print("Dies kann nicht wiederrufen werden!")
        print("Wenn du nicht einverstanden bist, wird das Spiel nicht gestartet!")
        print("------------------------------------------------")
        self.start_allowed = input("Um dies zu bestätigen, antworten sie mit 'OK' und drücken sie Enter: ")

        if self.start_allowed != "OK":
            print("------------------------------------------------")
            print("OK, du hast die Bedingungen nicht akzeptiert!")
            print("Deswegen wird das Setup nun beendet!")
            print("Um die Bedingungen doch zu akzeptieren, starte das Spiel neu und akzeptiere & bestätige dann alle Bedingungen!")
            print("------------------------------------------------")
            arcade.close_window()
            arcade.exit()
        else:
            print("------------------------------------------------")
            print("Danke das du die Bedingungen akzeptiert hast!")
            print("Das Spiel wird nun normal gestartet!")
            print("Warte einen Augenblick...")
            print("Game-Daten werden geladen...")
            print("Sprites werden geladen...")
            print("Level wird geladen...")
            print("Spieler wird erstellt...")
            print("Map wird geladen...")
        print("------------------------------------------------")
        print("Viel Spaß beim spielen!")
        print("Liebe Grüße, SampleCraft & Benjamin Hodzic")
        print("Game wird nun geladen...")
        print("Fenster wird erstellt...")
        print("Game erfolgreich gestartet!")
        print("Viel Glück! Möge deine Farm die größte werden!")
        print("Developer Note: Um das Game abzuwürgen(NICHT EMPFOHLEN: NUR wenn es sich aufgehängt hat -> ANSONSTEN: Q (im Game)) drücke Control + C(Mac) im Terminal!")
        print("------------------------------------------------")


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
            print("------------------------------------------------")
            print("OK, du hast das Spiel mit Q verlassen!")
            print("Deswegen wird das Spiel nun beendet!")
            print("Danke das du Farmers Land gespielt hast!")
            print("Liebe Grüße, SampleCraft & Benjamin Hodzic")
            print("------------------------------------------------")
            arcade.exit()
        elif symbol == arcade.key.E:
            self.aufnahme = True
        elif symbol == arcade.key.T:
            self.ablage = True
        elif symbol == arcade.key.R:
            self.__init__()
        elif symbol == arcade.key.SPACE:
            self.feld_nachpflanzen = True
        elif symbol == arcade.key.J:
            self.feld_ernten = True
        elif symbol == arcade.key.K:
            self.verkaufen = True

#
# COPYING THIS CODE IS FORBIDDEN!
# © Copyright Leo Göttlinger(aka. SampleCraft) 2025-2026
# -S-C- aka. SampleCraft
# Code by: SampleCraft
# Map by: Benjamin Hodzic, SampleCraft
#

    def on_key_release(self, symbol, modifiers):
        if symbol == arcade.key.UP or symbol == arcade.key.W:
            self.spielfigur.change_y = 0
        elif symbol == arcade.key.DOWN or symbol == arcade.key.S:
            self.spielfigur.change_y = 0
        elif symbol == arcade.key.LEFT or symbol == arcade.key.A:
            self.spielfigur.change_x = 0
        elif symbol == arcade.key.RIGHT or symbol == arcade.key.D:
            self.spielfigur.change_x = 0
        elif symbol == arcade.key.E:
            self.aufnahme = False
        elif symbol == arcade.key.T:
            self.ablage = False
        elif symbol == arcade.key.SPACE:
            self.feld_nachpflanzen = False
        elif symbol == arcade.key.J:
            self.feld_ernten = False
        elif symbol == arcade.key.K:
            self.verkaufen = False

#
# COPYING THIS CODE IS FORBIDDEN!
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
                self.hake_have = True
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

        if arcade.check_for_collision_with_list(self.spielfigur, self.item_tisch_sword) and self.sword_have == True and self.item_tisch_sword_have == True and self.aufnahme == True:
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

        # ========================================
        # FARMING SYSTEM - ANPFLANZEN (SPACE)
        # ========================================
        pflanz_kosten = 10  # Kosten für Saatgut

        if self.feld_nachpflanzen and self.geld >= pflanz_kosten:
            # Prüfe ob Spieler auf Ackerland steht
            if arcade.check_for_collision_with_list(self.spielfigur, self.ackerland_liste):
                # Finde die genaue Position auf dem Grid
                grid_x = int(self.spielfigur.center_x // 16)
                grid_y = int(self.spielfigur.center_y // 16)
                pos_key = (grid_x, grid_y)
                
                # Prüfe ob hier schon ein Crop ist
                if pos_key not in self.crop_zustaende:
                    # Pflanze Crop (zufällige Sorte)
                    crop_arten = ["Weizen", "Mais", "Karotten", "Tomaten"]
                    crop_art = random.choice(crop_arten)
                    self.crop_zustaende[pos_key] = {"art": crop_art, "stufe": 1, "zeit": 0}
                    self.geld -= pflanz_kosten
                    self.nachricht = f"Gepflanzt: {crop_art} (-{pflanz_kosten}€)"
                    self.nachricht_timer = 120  # 2 Sekunden bei 60 FPS
                    self.feld_nachpflanzen = False
#                    self.ackerland_liste.append(arcade.Sprite(f"{crop_art}.png", 1, center_x=grid_x*16+8, center_y=grid_y*16+8))

        # ========================================
        # FARMING SYSTEM - ERNTEN (J)
        # ========================================
        if self.feld_ernten:
            grid_x = int(self.spielfigur.center_x // 16)
            grid_y = int(self.spielfigur.center_y // 16)
            pos_key = (grid_x, grid_y)
            
            if pos_key in self.crop_zustaende:
                crop_daten = self.crop_zustaende[pos_key]
                if crop_daten["stufe"] >= 4:  # Nur reife Crops ernten
                    crop_art = crop_daten["art"]
                    self.inventar[crop_art] += 1
                    del self.crop_zustaende[pos_key]
                    self.nachricht = f"Geerntet! +1 {crop_art}"
                    self.nachricht_timer = 120
                self.feld_ernten = False

        # ========================================
        # FARMING SYSTEM - WACHSTUM
        # ========================================
        for pos_key, crop_daten in list(self.crop_zustaende.items()):
            if crop_daten["stufe"] < 4:
                crop_daten["zeit"] += delta_time
                # Wachstum alle 10 Sekunden eine Stufe
                if crop_daten["zeit"] >= 10:
                    crop_daten["stufe"] += 1
                    crop_daten["zeit"] = 0

        # ========================================
        # VERKAUFEN (K)
        # ========================================
        if self.verkaufen:
            # Verkaufe alle Items im Inventar
            verkaufs_preise = {
                "Weizen": 15,
                "Mais": 20,
                "Karotten": 25,
                "Tomaten": 30
            }
            
            gesamte_einnahmen = 0
            for crop_art, anzahl in self.inventar.items():
                if anzahl > 0:
                    preis = verkaufs_preise.get(crop_art, 10)
                    gesamte_einnahmen += preis * anzahl
                    self.inventar[crop_art] = 0
            
            if gesamte_einnahmen > 0:
                self.geld += gesamte_einnahmen
                self.nachricht = f"Verkauft! +{gesamte_einnahmen}€"
                self.nachricht_timer = 120
            else:
                self.nachricht = "Nichts zu verkaufen!"
                self.nachricht_timer = 60
            
            self.verkaufen = False

        # ========================================
        # NACHRICHT TIMER
        # ========================================
        if self.nachricht_timer > 0:
            self.nachricht_timer -= 1

#
# COPYING THIS CODE IS FORBIDDEN!
# © Copyright Leo Göttlinger(aka. SampleCraft) 2025-2026
# -S-C- aka. SampleCraft
# Code by: SampleCraft
# Map by: Benjamin Hodzic, SampleCraft
#
         
def on_draw(self):
        # Zuerst die Spielszene mit Spielerkamera zeichnen
        self.kamera.use()
        self.clear()
        self.szene.draw()
        
        # ========================================
        # UI ANZEIGE (Geld & Inventar) - mit UI Kamera
        # ========================================
        self.ui_kamera.use()
        
        # Geld Anzeige
        arcade.draw_text(f"Geld: {self.geld}€", 20, 810, arcade.color.GOLD, 20, bold=True)
        
        # Inventar Anzeige
        y_pos = 780
        arcade.draw_text("Inventar:", 20, y_pos, arcade.color.WHITE, 16, bold=True)
        y_pos -= 25
        for crop, anzahl in self.inventar.items():
            if anzahl > 0:
                arcade.draw_text(f"{crop}: {anzahl}", 20, y_pos, arcade.color.WHITE, 14)
                y_pos -= 20
        
        # Nachricht anzeigen (über dem Spieler)
        if self.nachricht_timer > 0:
            arcade.draw_text(self.nachricht, self.spielfigur.center_x - 80, self.spielfigur.center_y + 40, arcade.color.YELLOW, 16, bold=True)
        
        # Steuerung-Hinweise
        arcade.draw_text("SPACE=Pflanzen | J=Ernten | K=Verkaufen | E=Aufnehmen | T=Ablegen", 20, 30, arcade.color.LIGHT_GRAY, 12)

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
