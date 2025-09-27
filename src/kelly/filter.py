
import xml.etree.ElementTree as ET

# Filnamn
input_file = "kelly.xml"          # Din Kelly-XML
forbidden_file = "forbjudna.txt"  # Lista med svordomar/fula ord
output_file = "svenska_vanligaste_ord.txt"

# Läs in förbjudna ord
with open(forbidden_file, encoding="utf-8") as f:
    forbidden = set(word.strip().lower() for word in f if word.strip())

# Parsar XML
tree = ET.parse(input_file)
root = tree.getroot()

words = []
# Leta efter <feat att="writtenForm" val="...">
for feat in root.iter("feat"):
    if feat.get("att") == "writtenForm":
        word = feat.get("val", "").strip().lower()
        if word.isalpha() and word not in forbidden:
            words.append(word)

# Ta bort dubbletter men behåll ordning
seen = set()
filtered = []
for w in words:
    if w not in seen:
        filtered.append(w)
        seen.add(w)

# Skriv till fil
with open(output_file, "w", encoding="utf-8") as f:
    for w in filtered:
        f.write(w + "\n")

print(f"Klart! {len(filtered)} ord sparade i {output_file}")
