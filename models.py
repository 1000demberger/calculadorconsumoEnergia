
class Equipment:
    def __init__(self, name, brand, power_w, power_kwh):
        self.name = name
        self.brand = brand
        self.power_w = float(power_w)
        self.power_kwh = float(power_kwh)

    def to_dict(self):
        return {
            "name": self.name,
            "brand": self.brand,
            "power_w": self.power_w,
            "power_kwh": self.power_kwh
        }
class Residence:
    def __init__(self, name, tariff, note=""):
        self.name = name
        self.tariff = float(tariff)
        self.note = note

    def to_dict(self):
        return {
            "name": self.name,
            "tariff": self.tariff,
            "note": self.note
        }

