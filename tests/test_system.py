import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from modules.system import SystemModule

system = SystemModule()

print(system.get_battery_status())

from modules.system import SystemModule

system = SystemModule()

print(system.get_system_info())
from modules.system import SystemModule

system = SystemModule()

print(system.get_cpu_usage())
from modules.system import SystemModule

system = SystemModule()

print(system.get_ram_usage())

from modules.system import SystemModule

system = SystemModule()

print(system.get_disk_usage())
from modules.system import SystemModule

system = SystemModule()

print(system.get_uptime())