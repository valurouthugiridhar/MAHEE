"""
System Module
Provides access to operating system information.
"""

import psutil
import platform
import socket
from pathlib import Path
from datetime import datetime



class SystemModule:

    def get_uptime(self):
        """
        Returns how long the system has been running.
        """

        boot_time = datetime.fromtimestamp(psutil.boot_time())

        current_time = datetime.now()

        uptime = current_time - boot_time

        return uptime

    def get_system_info(self):

        return {

            "os": platform.system(),

            "release": platform.release(),

            "version": platform.version(),

            "machine": platform.machine(),

            "processor": platform.processor(),

            "python": platform.python_version(),

            "hostname": socket.gethostname()

        }

    def get_battery_status(self):
        """
        Returns battery information.

        Returns:
            dict | None
        """

        battery = psutil.sensors_battery()

        if battery is None:
            return None

        return {
            "percent": round(battery.percent),
            "charging": battery.power_plugged
        }

    def get_cpu_usage(self):
        """
        Returns the current CPU usage percentage.
        """

        return round(psutil.cpu_percent(interval=1))

    def get_ram_usage(self):
        """
        Returns current RAM usage percentage.
        """

        memory = psutil.virtual_memory()

        return round(memory.percent)

    def get_disk_usage(self):
        """
        Returns the current disk usage percentage.
        """

        drive = Path.home().anchor

        usage = psutil.disk_usage(drive)

        return round(usage.percent)