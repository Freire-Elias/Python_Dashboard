from Infrastructure.system_collector import collect_system
from Domain.system_status import SystemStatus

def get_system_status():
    cpu, ram_per, ram_free, ram_used, disk_per, disk_free, disk_used = collect_system()
    status = SystemStatus(
                        cpu,
                        ram_per,
                        ram_free,
                        ram_free,
                        disk_per,
                        disk_free,
                        disk_used
                        )
    return {
        "Cpu_%": status.cpu_per._value,
        "Ram_%": status.ram_per._value,
        "Ram_free": status.ram_free._value,
        "Ram_used": status.ram_used._value,
        "Disk_%": status.disk_per._value,
        "Disk_free": status.disk_free._value,
        "Disk_used": status.disk_used._value
    }

if __name__ == "__main__":
    status = get_system_status()
    print(status)
