from core.executor import CommandExecutor

def start_cli():
    executor = CommandExecutor()
    print("Python Terminal (type 'exit' to quit)")
    while True:
        cmd = input("> ")
        if cmd in ["exit", "quit"]:
            break
        output = executor.execute(cmd)
        print(output)
