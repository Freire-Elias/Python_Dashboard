class SystemStatus:
    def __init__(self, cpu_per, ram_per, ram_free, ram_used, disk_per, disk_free, disk_used):
        self.cpu_per = Percentage(cpu_per)
        self.ram_per = Percentage(ram_per)
        self.ram_free = GigaByte(ram_free)
        self.ram_used = GigaByte(ram_used)
        self.disk_per = Percentage(disk_per)
        self.disk_free = GigaByte(disk_free)
        self.disk_used = GigaByte(disk_used)

class Percentage:
    def __init__(self, valor: float):
        if valor < 0 or valor > 100:
            raise ValueError("Porcentagem inválida")
        self._value = valor

        @property
        def value():
            return self._value

        def __str__(self):
            return self._value

class GigaByte:
    def __init__(self, valor: int):
        self._value = valor / (1024 ** 3)

    @property
    def value(self):
        return self._value

    def __str__(self):
        return f"{self._value:.2f}"