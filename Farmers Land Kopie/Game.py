#
# COPYING THIS CODE IS FORBIDDEN!
# © Copyright Leo Göttlinger(aka. SampleCraft) 2025-2026
# -S-C- aka. SampleCraft
# Code by: SampleCraft
# Map by: Benjamin Hodzic, SampleCraft
#

import pyglet, arcade, random, os, yaml, json, hashlib, base64
from pathlib import Path

# Helper-Funktion für Hex-Farben
def hex_to_color(hex_str):
    """Konvertiert Hex-Farbstring zu RGB tuple"""
    hex_str = hex_str.lstrip('#')
    return tuple(int(hex_str[i:i+2], 16) for i in (0, 2, 4))

pyglet.options["osx_alt_loop"] = True

# ========================================
# KONFIGURATION & PFADE
# ========================================
SAVE_FOLDER = "Player-Data-Save"
AUTH_FILE = os.path.join(SAVE_FOLDER, "auth.yml.crypted-zip.saver")
PLAYER_DATA_FILE = os.path.join(SAVE_FOLDER, "player-data.yml")
TRUST_FILE = os.path.join(SAVE_FOLDER, "trust.yml.saver")
CONNECTED_FILE = os.path.join(SAVE_FOLDER, "connected.yml.status-saver")

# ========================================
# VERSCHLÜSSELUNG SYSTEM
# ========================================
class EncryptionManager:
    def __init__(self):
        self.encryption_key = None
        self.load_or_create_key()
    
    def load_or_create_key(self):
        """Lädt oder erstellt einen random encryption key"""
        key_file = os.path.join(SAVE_FOLDER, ".keystore")
        
        if os.path.exists(key_file):
            with open(key_file, 'r') as f:
                self.encryption_key = f.read().strip()
        else:
            # Erstelle neuen random key
            random_bytes = os.urandom(32)
            self.encryption_key = base64.b64encode(random_bytes).decode('utf-8')
            
            # Erstelle save ordner falls nicht vorhanden
            os.makedirs(SAVE_FOLDER, exist_ok=True)
            
            # Speichere key (im realen system wäre das verschlüsselt!)
            with open(key_file, 'w') as f:
                f.write(self.encryption_key)
    
    def encrypt_data(self, data):
        """Verschlüsselt daten mit xor (demo)"""
        if isinstance(data, dict):
            data = json.dumps(data)
        
        key_bytes = self.encryption_key.encode('utf-8')
        data_bytes = data.encode('utf-8')
        
        encrypted = bytearray()
        for i, byte in enumerate(data_bytes):
            encrypted.append(byte ^ key_bytes[i % len(key_bytes)])
        
        return base64.b64encode(bytes(encrypted)).decode('utf-8')
    
    def decrypt_data(self, encrypted_data):
        """Entschlüsselt daten"""
        try:
            key_bytes = self.encryption_key.encode('utf-8')
            encrypted = base64.b64decode(encrypted_data.encode('utf-8'))
            
            decrypted = bytearray()
            for i, byte in enumerate(encrypted):
                decrypted.append(byte ^ key_bytes[i % len(key_bytes)])
            
            result = bytes(decrypted).decode('utf-8')
            
            # Versuche als json zu parsen
            try:
                return json.loads(result)
            except:
                return result
        except:
            return None

# ========================================
# DATEI MANAGER
# ========================================
class SaveManager:
    def __init__(self, encryption):
        self.encryption = encryption
        os.makedirs(SAVE_FOLDER, exist_ok=True)
    
    def save_player_data(self, data):
        """Speichert player daten verschlüsselt"""
        encrypted = self.encryption.encrypt_data(data)
        with open(PLAYER_DATA_FILE, 'w') as f:
            f.write(encrypted)
    
    def load_player_data(self):
        """Lädt player daten"""
        if os.path.exists(PLAYER_DATA_FILE):
            with open(PLAYER_DATA_FILE, 'r') as f:
                encrypted = f.read()
                return self.encryption.decrypt_data(encrypted)
        return None
    
    def save_auth(self, data):
        """Speichert auth daten"""
        with open(AUTH_FILE, 'w') as f:
            yaml.dump(data, f)
    
    def load_auth(self):
        """Lädt auth daten"""
        if os.path.exists(AUTH_FILE):
            with open(AUTH_FILE, 'r') as f:
                return yaml.safe_load(f)
        return {}
    
    def check_agreements_accepted(self):
        """Prüft ob alle agbs acceptet sind"""
        auth_data = self.load_auth()
        
        agbs = auth_data.get('agbs-accepted', False)
        privacy = auth_data.get('privacy-policy-accepted', False)
        terms = auth_data.get('terms-of-service-accepted', False)
        
        return agbs == True and privacy == True and terms == True

# ========================================
# SPIEL VARIABLEN
# ========================================
class GameData:
    def __init__(self):
        # Start Werte
        self.geld = 100
        self.inventar = {
            "Weizen": 0,
            "Mais": 0,
            "Karotten": 0,
            "Tomaten": 0
        }
        self.crop_zustaende = {}
        self.spielfigur_x = 100
        self.spielfigur_y = 700
        self.hake_have = False
        self.sichel_have = False
        self.sword_have = False
        self.item_tisch_hake_have = True
        self.item_tisch_sichel_have = True
        self.item_tisch_sword_have = True
    
    def to_dict(self):
        # Konvertiere tuple keys zu strings für JSON serialization
        crop_zustaende_str_keys = {f"{k[0]},{k[1]}": v for k, v in self.crop_zustaende.items()}
        return {
            'geld': self.geld,
            'inventar': self.inventar,
            'crop_zustaende': crop_zustaende_str_keys,
            'spielfigur_x': self.spielfigur_x,
            'spielfigur_y': self.spielfigur_y,
            'hake_have': self.hake_have,
            'sichel_have': self.sichel_have,
            'sword_have': self.sword_have,
            'item_tisch_hake_have': self.item_tisch_hake_have,
            'item_tisch_sichel_have': self.item_tisch_sichel_have,
            'item_tisch_sword_have': self.item_tisch_sword_have
        }
    
    def from_dict(self, data):
        if data:
            self.geld = data.get('geld', 100)
            self.inventar = data.get('inventar', self.inventar)
            
            # Konvertiere string keys zurück zu tuples
            crop_data = data.get('crop_zustaende', {})
            self.crop_zustaende = {}
            for key, value in crop_data.items():
                parts = key.split(',')
                self.crop_zustaende[(int(parts[0]), int(parts[1]))] = value
            
            self.spielfigur_x = data.get('spielfigur_x', 100)
            self.spielfigur_y = data.get('spielfigur_y', 700)
            self.hake_have = data.get('hake_have', False)
            self.sichel_have = data.get('sichel_have', False)
            self.sword_have = data.get('sword_have', False)
            self.item_tisch_hake_have = data.get('item_tisch_hake_have', True)
            self.item_tisch_sichel_have = data.get('item_tisch_sichel_have', True)
            self.item_tisch_sword_have = data.get('item_tisch_sword_have', True)

# ========================================
# HAUPT SPIEL KLASSE
# ========================================
class FarmersLand(arcade.Window):
    def __init__(self):
        super().__init__(1180, 850, "Farmers Land Beta 0.2")
        
        # Manager initialisieren
        self.encryption = EncryptionManager()
        self.save_manager = SaveManager(self.encryption)
        
        # Prüfe agreements
        self.agreements_accepted = self.save_manager.check_agreements_accepted()
        
        # Game data
        self.game_data = GameData()
        
        # Lade gespeicherte daten wenn vorhanden
        saved_data = self.save_manager.load_player_data()
        if saved_data:
            self.game_data.from_dict(saved_data)
            print("Spielstand geladen!")
        
        # Setup machen wenn nötig
        if not self.agreements_accepted:
            self.run_setup()
        else:
            print("Wilkommen zurück! Setup übersprungen.")
        
        # Grafik laden
        self.setup_graphics()
        
        # Auto-save timer
        self.save_timer = 0
        
        print("Spiel erfolgreich gestartet!")
    
    def setup_graphics(self):
        """Lädt alle grafiken und maps"""
        arcade.set_background_color(arcade.color.GO_GREEN)
        
        try:
            self.tile_map = arcade.load_tilemap("Map1.tmx", use_spatial_hash=True)
            self.szene = arcade.Scene.from_tilemap(self.tile_map)
        except Exception as e:
            print(f"Fehler beim laden der Map: {e}")
            # Erstelle leere szene falls map nicht gefunden
            self.szene = arcade.Scene()
        
        # Spieler
        self.spielerliste = arcade.SpriteList()
        self.spielfigur = arcade.Sprite("1_idle.png", 1)
        self.spielfigur.center_x = self.game_data.spielfigur_x
        self.spielfigur.center_y = self.game_data.spielfigur_y
        self.szene.add_sprite("Spielfigur", self.spielfigur)
        self.spielerliste.append(self.spielfigur)
        
        # Kameras
        self.kamera = arcade.camera.Camera2D()
        self.ui_kamera = arcade.camera.Camera2D()
        
        # Solid listen
        self.solid_liste = [
            self.szene.get_sprite_list("Solid"),
            self.szene.get_sprite_list("Tile Layer 1"), 
            self.szene.get_sprite_list("Deko"),
            self.szene.get_sprite_list("Npc Haus"),
            self.szene.get_sprite_list("Mine"),
            self.szene.get_sprite_list("Wasser"),
            self.szene.get_sprite_list("NPC"),
            self.szene.get_sprite_list("Wald"),
            self.szene.get_sprite_list("Tiere_Zaun"),
            self.szene.get_sprite_list("Pfeiler")
        ]
        
        # Physics
        self.physik_engine = arcade.PhysicsEngineSimple(self.spielfigur, self.solid_liste)
        
        # Item listen
        self.hake = self.szene.get_sprite_list("Hake")
        self.sword = self.szene.get_sprite_list("Schwert")
        self.sichel = self.szene.get_sprite_list("Sichel")
        
        self.item_tisch_hacke = self.szene.get_sprite_list("Item Tisch Sense")
        self.item_tisch_sichel = self.szene.get_sprite_list("Item Tisch Sichel")
        self.item_tisch_sword = self.szene.get_sprite_list("Item Tisch Schwert")
        
        # Ackerland
        self.ackerland_liste = self.szene.get_sprite_list("Ackerland")
        
        # Status variablen
        self.aufnahme = False
        self.ablage = False
        self.feld_nachpflanzen = False
        self.feld_ernten = False
        self.verkaufen = False
        
        # Nachrichten
        self.nachricht = ""
        self.nachricht_timer = 0
        
        # Menu state
        self.in_start_menu = True
    
    def run_setup(self):
        """Zeigt das Setup menu"""
        print("=" * 50)
        print("SETUP ASSISTENT - Farmers Land")
        print("=" * 50)
        print("Willkommen zu Farmers Land!")
        print("")
        print("Info:")
        print("Code by SampleCraft")
        print("Map by Benjamin Hodzic, SampleCraft")
        print("")
        print("Copyright Info:")
        print("Dieses Spiel und der gesamte Code ist urheberrechtlich geschützt!")
        print("© Copyright Leo Göttlinger(aka. SampleCraft) 2025-2026")
        print("")
        print("AGBs und Bedingungen:")
        print("")
        
        agbs_text = """
Durch das starten des Spiels akzeptierst du die folgenden Bedingungen:

1. Ich bestätige, dass ich Sicherheitslücken oder Fehler im Spiel nicht ausnutzen werde und diese dem Entwickler melden werde!

2. Ich bestätige, dass ich den Code oder den GESAMTEN ORDNER nicht kopieren oder verbreiten werde, außer mit ausdrücklicher Genehmigung!

3. Ich bestätige, dass ich das Spiel nur für den privaten Gebrauch nutze und nicht für kommerzielle Zwecke ohne Genehmigung!

4. Ich bestätige, dass ich keine Cheats, Hacks oder Mods verwenden werde!

5. Ich bestätige, dass ich das Spiel nicht dekompilieren oder reverse engineering betreiben werde!

6. Dies kann nicht widerrufen werden!
"""
        print(agbs_text)
        
        answer = input("Um dies zu bestätigen, antworte mit 'OK': ")
        
        if answer.upper() != "OK":
            print("OK, du hast die Bedingungen nicht akzeptiert!")
            print("Das Spiel wird beendet.")
            arcade.exit()
            return
        
        # Speichere acceptance
        auth_data = self.save_manager.load_auth()
        auth_data['agbs-accepted'] = True
        auth_data['privacy-policy-accepted'] = True
        auth_data['terms-of-service-accepted'] = True
        auth_data['authed'] = True
        auth_data['status'] = 'active'
        auth_data['trust'] = True
        self.save_manager.save_auth(auth_data)
        
        print("")
        print("Danke! Das Spiel wird nun gestartet...")
        print("Viel Spaß!")
    
    def on_key_press(self, symbol, modifiers):
        # Im Startmenü
        if self.in_start_menu:
            if symbol == arcade.key.ENTER or symbol == arcade.key.SPACE:
                self.in_start_menu = False
                return
        
        # Im Spiel
        if symbol == arcade.key.UP or symbol == arcade.key.W:
            self.spielfigur.change_y = 3
        elif symbol == arcade.key.LEFT or symbol == arcade.key.A:
            self.spielfigur.change_x = -3
        elif symbol == arcade.key.DOWN or symbol == arcade.key.S:
            self.spielfigur.change_y = -3
        elif symbol == arcade.key.RIGHT or symbol == arcade.key.D:
            self.spielfigur.change_x = 3
        elif symbol == arcade.key.Q:
            self.save_and_exit()
        elif symbol == arcade.key.E:
            self.aufnahme = True
        elif symbol == arcade.key.T:
            self.ablage = True
        elif symbol == arcade.key.R:
            self.restart_game()
        elif symbol == arcade.key.SPACE:
            self.feld_nachpflanzen = True
        elif symbol == arcade.key.J:
            self.feld_ernten = True
        elif symbol == arcade.key.K:
            self.verkaufen = True
    
    def on_key_release(self, symbol, modifiers):
        if symbol in [arcade.key.UP, arcade.key.W, arcade.key.DOWN, arcade.key.S]:
            self.spielfigur.change_y = 0
        elif symbol in [arcade.key.LEFT, arcade.key.A, arcade.key.RIGHT, arcade.key.D]:
            self.spielfigur.change_x = 0
        elif symbol == arcade.key.E:
            self.aufnahme = False
        elif symbol == arcade.key.T:  # FIX: war falsch R, sollte T sein
            self.ablage = False
        elif symbol == arcade.key.SPACE:
            self.feld_nachpflanzen = False
        elif symbol == arcade.key.J:
            self.feld_ernten = False
        elif symbol == arcade.key.K:
            self.verkaufen = False
    
    def save_and_exit(self):
        """Speichert und beendet das spiel"""
        # Spieler position speichern
        self.game_data.spielfigur_x = self.spielfigur.center_x
        self.game_data.spielfigur_y = self.spielfigur.center_y
        
        # Speichern
        self.save_manager.save_player_data(self.game_data.to_dict())
        
        print("Spielstand gespeichert!")
        print("Auf wiedersehen!")
        arcade.exit()
    
    def restart_game(self):
        """Startet das spiel neu"""
        self.save_and_exit()
    
    def on_update(self, delta_time):
        if self.in_start_menu:
            return
        
        # Auto-save alle 30 sekunden
        self.save_timer += delta_time
        if self.save_timer >= 30:
            self.game_data.spielfigur_x = self.spielfigur.center_x
            self.game_data.spielfigur_y = self.spielfigur.center_y
            self.save_manager.save_player_data(self.game_data.to_dict())
            self.save_timer = 0
        
        # Kamera folgen
        self.kamera.position = (self.spielfigur.center_x, self.spielfigur.center_y)
        
        # Physics
        self.physik_engine.update()
        
        # Item aufheben
        self.handle_item_pickup()
        
        # Farming
        self.handle_farming()
        
        # Nachricht timer
        if self.nachricht_timer > 0:
            self.nachricht_timer -= 1
    
    def handle_item_pickup(self):
        """Behandelt Item aufheben und ablegen"""
        
        # Hake aufheben
        if arcade.check_for_collision_with_list(self.spielfigur, self.hake):
            for hak in arcade.check_for_collision_with_list(self.spielfigur, self.hake):
                self.game_data.hake_have = True  # FIX: war hak_have
            hak.kill()
            self.nachricht = "Hake aufgenommen!"
            self.nachricht_timer = 60
        
        # Sichel aufheben
        if arcade.check_for_collision_with_list(self.spielfigur, self.sichel):
            for sichl in arcade.check_for_collision_with_list(self.spielfigur, self.sichel):
                self.game_data.sichel_have = True
            sichl.kill()
            self.nachricht = "Sichel aufgenommen!"
            self.nachricht_timer = 60
        
        # Schwert aufheben
        if arcade.check_for_collision_with_list(self.spielfigur, self.sword):
            for schwert in arcade.check_for_collision_with_list(self.spielfigur, self.sword):
                self.game_data.sword_have = True
            schwert.kill()
            self.nachricht = "Schwert aufgenommen!"
            self.nachricht_timer = 60
        
        # Item tisch - ablegen
        if arcade.check_for_collision_with_list(self.spielfigur, self.item_tisch_hacke):
            if self.game_data.hake_have and self.ablage and self.game_data.item_tisch_hake_have == False:
                self.game_data.hake_have = False
                self.game_data.item_tisch_hake_have = True
                self.ablage = False
                self.nachricht = "Hake abgelegt!"
                self.nachricht_timer = 60
        
        if arcade.check_for_collision_with_list(self.spielfigur, self.item_tisch_sichel):
            if self.game_data.sichel_have and self.ablage and self.game_data.item_tisch_sichel_have == False:
                self.game_data.sichel_have = False
                self.game_data.item_tisch_sichel_have = True
                self.ablage = False
                self.nachricht = "Sichel abgelegt!"
                self.nachricht_timer = 60
        
        if arcade.check_for_collision_with_list(self.spielfigur, self.item_tisch_sword):
            if self.game_data.sword_have and self.ablage and self.game_data.item_tisch_sword_have == False:
                self.game_data.sword_have = False
                self.game_data.item_tisch_sword_have = True
                self.ablage = False
                self.nachricht = "Schwert abgelegt!"
                self.nachricht_timer = 60
        
        # Item tisch - aufnehmen
        if arcade.check_for_collision_with_list(self.spielfigur, self.item_tisch_hacke):
            if not self.game_data.hake_have and self.aufnahme and self.game_data.item_tisch_hake_have:
                self.game_data.hake_have = True
                self.game_data.item_tisch_hake_have = False
                self.aufnahme = False
                self.nachricht = "Hake aufgenommen!"
                self.nachricht_timer = 60
        
        if arcade.check_for_collision_with_list(self.spielfigur, self.item_tisch_sichel):
            if not self.game_data.sichel_have and self.aufnahme and self.game_data.item_tisch_sichel_have:
                self.game_data.sichel_have = True
                self.game_data.item_tisch_sichel_have = False
                self.aufnahme = False
                self.nachricht = "Sichel aufgenommen!"
                self.nachricht_timer = 60
        
        if arcade.check_for_collision_with_list(self.spielfigur, self.item_tisch_sword):
            if not self.game_data.sword_have and self.aufnahme and self.game_data.item_tisch_sword_have:
                self.game_data.sword_have = True
                self.game_data.item_tisch_sword_have = False
                self.aufnahme = False
                self.nachricht = "Schwert aufgenommen!"
                self.nachricht_timer = 60
    
    def handle_farming(self):
        """Behandelt farming system"""
        
        # Pflanzen (SPACE)
        if self.feld_nachpflanzen and self.game_data.geld >= 10:
            if arcade.check_for_collision_with_list(self.spielfigur, self.ackerland_liste):
                grid_x = int(self.spielfigur.center_x // 16)
                grid_y = int(self.spielfigur.center_y // 16)
                pos_key = (grid_x, grid_y)
                
                if pos_key not in self.game_data.crop_zustaende:
                    crop_arten = ["Weizen", "Mais", "Karotten", "Tomaten"]
                    crop_art = random.choice(crop_arten)
                    self.game_data.crop_zustaende[pos_key] = {
                        "art": crop_art, 
                        "stufe": 1, 
                        "zeit": 0
                    }
                    self.game_data.geld -= 10
                    self.nachricht = f"Gepflanzt: {crop_art} (-10€)"
                    self.nachricht_timer = 120
                    self.feld_nachpflanzen = False
        
        # Ernten (J)
        if self.feld_ernten:
            grid_x = int(self.spielfigur.center_x // 16)
            grid_y = int(self.spielfigur.center_y // 16)
            pos_key = (grid_x, grid_y)
            
            if pos_key in self.game_data.crop_zustaende:
                crop_daten = self.game_data.crop_zustaende[pos_key]
                if crop_daten["stufe"] >= 4:
                    crop_art = crop_daten["art"]
                    self.game_data.inventar[crop_art] += 1
                    del self.game_data.crop_zustaende[pos_key]
                    self.nachricht = f"Geerntet! +1 {crop_art}"
                    self.nachricht_timer = 120
            self.feld_ernten = False
        
        # Wachstum
        for pos_key, crop_daten in list(self.game_data.crop_zustaende.items()):
            if crop_daten["stufe"] < 4:
                crop_daten["zeit"] += 1/60  # Annahme 60 FPS
                if crop_daten["zeit"] >= 10:
                    crop_daten["stufe"] += 1
                    crop_daten["zeit"] = 0
        
        # Verkaufen (K)
        if self.verkaufen:
            verkaufs_preise = {
                "Weizen": 15,
                "Mais": 20,
                "Karotten": 25,
                "Tomaten": 30
            }
            
            gesamte_einnahmen = 0
            for crop_art, anzahl in self.game_data.inventar.items():
                if anzahl > 0:
                    preis = verkaufs_preise.get(crop_art, 10)
                    gesamte_einnahmen += preis * anzahl
                    self.game_data.inventar[crop_art] = 0
            
            if gesamte_einnahmen > 0:
                self.game_data.geld += gesamte_einnahmen
                self.nachricht = f"Verkauft! +{gesamte_einnahmen}€"
                self.nachricht_timer = 120
            else:
                self.nachricht = "Nichts zu verkaufen!"
                self.nachricht_timer = 60
            
            self.verkaufen = False
    
    def on_draw(self):
        self.clear()
        
        if self.in_start_menu:
            self.draw_start_menu()
        else:
            self.draw_game()
    
    def draw_start_menu(self):
        """Zeichnet das coole Startmenü"""
        # Hintergrund
        self.kamera.use()
        
        # Deko hintergrund - lrbt = left, right, bottom, top
        arcade.draw_lrbt_rectangle_filled(0, 1180, 0, 850, hex_to_color("2D5A27"))
        
        # Sonnenuntergang effekt
        for i in range(10):
            y = 850 - (i * 30)
            color = hex_to_color("FF6B35")
            alpha = max(50, 255 - (i * 20))
            # Als Rechteck zeichnen
            arcade.draw_lrbt_rectangle_filled(0, 1180, y, y + 20, (color[0], color[1], color[2], alpha))
        
        # Berge im hintergrund
        arcade.draw_triangle_filled(200, 300, 400, 600, 0, 300, hex_to_color("3D5C3D"))
        arcade.draw_triangle_filled(500, 400, 800, 700, 200, 400, hex_to_color("2D4A2D"))
        arcade.draw_triangle_filled(900, 350, 1100, 600, 700, 350, hex_to_color("3D5C3D"))
        
        # Bäume
        for i in range(5):
            x = 100 + i * 200
            # Baumstamm: center_x=x, center_y=250, width=20, height=80
            arcade.draw_lrbt_rectangle_filled(x - 10, x + 10, 210, 290, arcade.color.BROWN)
            # Baumkrone
            arcade.draw_circle_filled(x, 300, 50, hex_to_color("228B22"))
            arcade.draw_circle_filled(x - 20, 280, 30, hex_to_color("2E8B2E"))
            arcade.draw_circle_filled(x + 20, 280, 30, hex_to_color("2E8B2E"))
        
        # Haus
        house_x, house_y = 900, 200
        # Haus fundament: center_x=house_x, center_y=house_y, width=150, height=100
        arcade.draw_lrbt_rectangle_filled(house_x - 75, house_x + 75, house_y - 50, house_y + 50, hex_to_color("8B4513"))
        # Dach
        arcade.draw_triangle_filled(house_x, house_y + 100, house_x - 90, house_y + 50, house_x + 90, house_y + 50, hex_to_color("A0522D"))
        # Tür: center_x=house_x, center_y=house_y-20, width=30, height=60
        arcade.draw_lrbt_rectangle_filled(house_x - 15, house_x + 15, house_y - 50, house_y + 10, hex_to_color("654321"))
        # Fenster: center_x=house_x-40, center_y=house_y+20, width=25, height=25
        arcade.draw_lrbt_rectangle_filled(house_x - 52, house_x - 27, house_y + 7, house_y + 32, arcade.color.YELLOW)
        arcade.draw_lrbt_rectangle_filled(house_x + 27, house_x + 52, house_y + 7, house_y + 32, arcade.color.YELLOW)
        
        # UI Kamera
        self.ui_kamera.use()
        
        # Start menü panel
        panel_width = 500
        panel_height = 400
        panel_x = 590
        panel_y = 500
        
        # Panel hintergrund mit transparenz: center_x=panel_x, center_y=panel_y, width=500, height=400
        arcade.draw_lrbt_rectangle_filled(panel_x - 250, panel_x + 250, panel_y - 200, panel_y + 200, 
            hex_to_color("1A1A2E"))
        # Outline: center_x=panel_x, center_y=panel_y, width=500, height=400
        arcade.draw_lrbt_rectangle_outline(panel_x - 250, panel_x + 250, panel_y - 200, panel_y + 200, 
            arcade.color.GOLD, 4)
        
        # Titel
        arcade.draw_text("FARMERS LAND", panel_x, panel_y + 140, 
            arcade.color.GOLD, 48, bold=True, anchor_x="center")
        arcade.draw_text("Beta 0.2", panel_x, panel_y + 100, 
            arcade.color.WHITE, 20, anchor_x="center")
        
        # Linie
        arcade.draw_line(panel_x - 200, panel_y + 80, panel_x + 200, panel_y + 80, arcade.color.GOLD, 2)
        
        # Untertitel
        arcade.draw_text("Dein Farming Abenteuer wartet!", panel_x, panel_y + 50, 
            arcade.color.LIGHT_GRAY, 16, anchor_x="center")
        
        # Features
        features = [
            "🌾 Anpflanzen & Ernten",
            "💰 Handel & Verkaufen", 
            "🏠 Bauen & Erkunden",
            "💾 Automatisches Speichern"
        ]
        
        for i, feature in enumerate(features):
            y = panel_y + 10 - i * 30
            arcade.draw_text(feature, panel_x - 150, y, arcade.color.WHITE, 16)
        
        # Start button bereich: center_x=panel_x, center_y=panel_y-120, width=300, height=50
        arcade.draw_lrbt_rectangle_filled(panel_x - 150, panel_x + 150, panel_y - 145, panel_y - 95, hex_to_color("4A7C59"))
        arcade.draw_lrbt_rectangle_outline(panel_x - 150, panel_x + 150, panel_y - 145, panel_y - 95, arcade.color.GOLD, 2)
        arcade.draw_text("DRÜCKE ENTER ZU STARTEN", panel_x, panel_y - 130, 
            arcade.color.WHITE, 18, bold=True, anchor_x="center")
        
        # Credits
        arcade.draw_text("© 2025-2026 SampleCraft & Benjamin Hodzic", panel_x, panel_y - 170, 
            arcade.color.DARK_GRAY, 12, anchor_x="center")
        
        # Steuerung hint
        arcade.draw_text("WASD/ Pfeile = Bewegen | SPACE = Pflanze | J = Ernte | K = Verkaufen | E = Aufheben | T = Ablegen | Q = Beenden", 
            590, 50, arcade.color.LIGHT_GRAY, 10, anchor_x="center")
    
    def draw_game(self):
        """Zeichnet das spiel"""
        # Spielszene
        self.kamera.use()
        self.szene.draw()
        
        # UI
        self.ui_kamera.use()
        
        # Geld
        arcade.draw_text(f"Geld: {self.game_data.geld}€", 20, 810, arcade.color.GOLD, 20, bold=True)
        
        # Inventar
        y_pos = 780
        arcade.draw_text("Inventar:", 20, y_pos, arcade.color.WHITE, 16, bold=True)
        y_pos -= 25
        for crop, anzahl in self.game_data.inventar.items():
            if anzahl > 0:
                arcade.draw_text(f"{crop}: {anzahl}", 20, y_pos, arcade.color.WHITE, 14)
                y_pos -= 20
        
        # Aktuelle Items
        items_text = "Items: "
        if self.game_data.hake_have:
            items_text += "[Hake] "
        if self.game_data.sichel_have:
            items_text += "[Sichel] "
        if self.game_data.sword_have:
            items_text += "[Schwert] "
        
        if items_text != "Items: ":
            arcade.draw_text(items_text, 20, y_pos - 10, arcade.color.CYAN, 14)
        
        # Nachricht
        if self.nachricht_timer > 0:
            arcade.draw_text(self.nachricht, self.spielfigur.center_x - 80, 
                self.spielfigur.center_y + 40, arcade.color.YELLOW, 16, bold=True)
        
        # Steuerung
        arcade.draw_text("SPACE=Pflanzen | J=Ernten | K=Verkaufen | E=Aufnehmen | T=Ablegen | Q=Beenden/Speichern", 
            590, 30, arcade.color.LIGHT_GRAY, 12, anchor_x="center")

# ========================================
# HAUPT PROGRAMM
# ========================================
if __name__ == "__main__":
    window = FarmersLand()
    arcade.run()

