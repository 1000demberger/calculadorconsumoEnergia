
import json
import os
from models import Equipment, Residence


DATA_DIR = "data"
FILE_EQ = os.path.join(DATA_DIR, "equipment.json")
FILE_RES = os.path.join(DATA_DIR, "residences.json")

INITIAL = [
    ("Geladeira Frost Free 400L", "Brastemp", 150),
    ("Geladeira Consul 300L", "Consul", 130),
    ("Ar-Condicionado Split 9000 BTU", "LG", 1200),
    ("Ar-Condicionado Split 12000 BTU", "Samsung", 1500),
    ("Micro-ondas 30L", "Electrolux", 1400),
    ("Micro-ondas 20L", "Panasonic", 1200),
    ("Televisor LED 55", "Samsung", 120),
    ("Televisor LED 32", "LG", 60),
    ("Computador Desktop", "Dell", 300),
    ("Notebook", "Lenovo", 90),
    ("Roteador Wi-Fi", "TP-Link", 10),
    ("Ventilador", "Mondial", 80),
    ("Aspirador de Pó", "Philips", 1600),
    ("Máquina de Lavar 12kg", "Electrolux", 500),
    ("Lava e Seca 11kg", "Samsung", 700),
    ("Ferro de Passar", "Arno", 1200),
    ("Chuveiro elétrico 5500W", "Lorenzetti", 5500),
    ("Chuveiro elétrico 7500W", "Hydra", 7500),
    ("Liquidificador", "Arno", 500),
    ("Sanduicheira", "Britânia", 800),
    ("Forno Elétrico 44L", "Philco", 1600),
    ("Torradeira", "Cadence", 800),
    ("Secador de Cabelo", "Taiff", 1900),
    ("Barbeador elétrico", "Philips", 10),
    ("Carregador de celular", "Samsung", 5),
    ("Carregador de notebook", "Dell", 65),
    ("Video Game PS5", "Sony", 200),
    ("Video Game Xbox Series X", "Microsoft", 180),
    ("Máquina de Costura", "Singer", 90),
    ("Purificador de água", "IBBL", 80),
    ("Desumidificador", "Gree", 300),
    ("Umidificador", "Philco", 35),
    ("Lâmpada LED 9W", "Osram", 9),
    ("Lâmpada LED 14W", "Philips", 14),
    ("Impressora a Laser", "HP", 500),
    ("Monitor 24", "AOC", 30),
    ("Monitor 27", "Dell", 40),
    ("Home Theater", "Sony", 250),
    ("Fogão Elétrico", "Midea", 1500)
]

def ensure_data():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
    if not os.path.exists(FILE_EQ):
        data = []
        for name, brand, w in INITIAL:
            data.append({
                "name": name,
                "brand": brand,
                "power_w": w,
                "power_kwh": round(w/1000, 3)
            })
        with open(FILE_EQ, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

def load_equipment():
    ensure_data()
    with open(FILE_EQ, "r", encoding="utf-8") as f:
        data = json.load(f)
    lista = [Equipment(d["name"], d["brand"], d["power_w"], d["power_kwh"]) for d in data]
    lista.sort(key=lambda x: x.name.lower())
    return lista

def save_equipment(lista):
    data = [e.to_dict() for e in lista]
    with open(FILE_EQ, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def add_equipment(name, brand, power_w):
    lista = load_equipment()
    power_kwh = round(float(power_w)/1000, 3)
    lista.append(Equipment(name, brand, float(power_w), power_kwh))
    save_equipment(lista)

def edit_equipment(old_name, name, brand, power_w):
    lista = load_equipment()
    for e in lista:
        if e.name == old_name:
            e.name = name
            e.brand = brand
            e.power_w = float(power_w)
            e.power_kwh = round(float(power_w)/1000, 3)
            break
    save_equipment(lista)

def delete_equipment(name):
    lista = load_equipment()
    lista = [e for e in lista if e.name != name]
    save_equipment(lista)

# ===== RESIDÊNCIAS =====
FILE_RES = os.path.join(DATA_DIR, "residences.json")

def ensure_residences():
    if not os.path.exists(FILE_RES):
        with open(FILE_RES, "w", encoding="utf-8") as f:
            json.dump([], f, indent=4)

def load_residences():
    ensure_residences()
    with open(FILE_RES, "r", encoding="utf-8") as f:
        data = json.load(f)
    lista = [Residence(d["name"], d["tariff"], d.get("note", "")) for d in data]
    lista.sort(key=lambda x: x.name.lower())
    return lista

def save_residences(lista):
    data = [r.to_dict() for r in lista]
    with open(FILE_RES, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def add_residence(name, tariff, note):
    lista = load_residences()
    lista.append(Residence(name, tariff, note))
    save_residences(lista)

def edit_residence(old_name, name, tariff, note):
    lista = load_residences()
    for r in lista:
        if r.name == old_name:
            r.name = name
            r.tariff = float(tariff)
            r.note = note
            break
    save_residences(lista)

def delete_residence(name):
    lista = load_residences()
    lista = [r for r in lista if r.name != name]
    save_residences(lista)

