import psutil
from psutil import virtual_memory


def collect_system():
    disk = psutil.disk_usage("/")
    ram = psutil.virtual_memory()
    cpu_per = psutil.cpu_percent(1)
    ram_per = ram.percent
    ram_free = ram.free
    ram_used = ram.used
    disk_per = disk.percent
    disk_free = disk.free
    disk_used= disk.used


    return cpu_per, ram_per, ram_free, ram_used, disk_per, disk_free, disk_used

if __name__ == "__main__":
    print(collect_system())