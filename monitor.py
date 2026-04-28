import psutil
from tickets import create_ticket
from logger import log_info

# ✅ This function MUST exist
def monitor_system():
    try:
        cpu = psutil.cpu_percent(interval=1)
        ram = psutil.virtual_memory().percent
        disk = psutil.disk_usage('/').percent

        print(f"CPU: {cpu}% | RAM: {ram}% | DISK: {disk}%")

        if cpu > 90:
            create_ticket("System", "IT", "Server Down", "Monitoring")
            log_info("High CPU Alert")

        if ram > 95:
            create_ticket("System", "IT", "Server Down", "Monitoring")
            log_info("High RAM Alert")

        if disk > 90:
            create_ticket("System", "IT", "Disk Full", "Monitoring")
            log_info("High Disk Usage Alert")

    except Exception as e:
        log_info(f"Monitoring Error: {str(e)}")