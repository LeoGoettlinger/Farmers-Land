# Aufagabe 1.1 (5 Punkte)
# Erstelle ein Dictionary für folgende Zuordnungen und speichere es in der  Variable "hauptstädte":
#  ...
hauptstädte = { 
    "Sao Tome": "Sao Tome",
    "Laos": "Vientiane", 
    "Malta": "Valletta",
    "Chille": "Santiago de Chile"
}
# Aufgabe 1.2 (5 Punkte)
# Füge dem Dictionary "hauptstädte" die Übersetzung "Oman" -> "Maskat" hinzu.
hauptstädte.update({"Oman": "Maskat"})

# Oder

hauptstädte["Oman"] = "Maskat"

# Aufgabe 1.3 (5 Punkte)
# Schreibe eine Schleife, die alle Schlüssel-Werte-Paare des Dictionaries "hauptstädte" ausgibt.
for key, value in hauptstädte.items():
    print(key, "->", value)