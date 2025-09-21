import psutil

class SystemCommands:
    def cpu(self):
        return f"CPU Usage: {psutil.cpu_percent()}%"

    def memory(self):
        mem = psutil.virtual_memory()
        return f"Memory: {mem.percent}% used"

    def processes(self):
        procs = [p.info for p in psutil.process_iter(attrs=['pid', 'name'])]
        return "\n".join([f"{p['pid']}: {p['name']}" for p in procs[:10]])
