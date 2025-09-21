import os
import shlex
from core.commands import FileCommands

class CommandExecutor:
    def __init__(self):
        self.cmds = FileCommands()
        # List of all supported commands
        self.command_list = [
            "ls", "cd", "pwd", "mkdir", "rm", "cp", "mv",
            "touch", "cat", "echo", "head", "tail", "find",
            "tree", "date", "cpu", "memory", "ps", "clear", "help"
        ]

    # ----------------------------
    # Execute command from string
    # ----------------------------
    def execute(self, command_line):
        try:
            if not command_line.strip():
                return ""

            # Split command using shlex to handle quotes
            parts = shlex.split(command_line)
            cmd = parts[0]
            args = parts[1:]

            # Map command to FileCommands methods
            if cmd == "ls":
                return self.cmds.ls(*args)
            elif cmd == "pwd":
                return self.cmds.pwd()
            elif cmd == "cd":
                return self.cmds.cd(*args)
            elif cmd == "mkdir":
                return self.cmds.mkdir(*args)
            elif cmd == "rm":
                return self.cmds.rm(*args)
            elif cmd == "cp":
                return self.cmds.cp(*args)
            elif cmd == "mv":
                return self.cmds.mv(*args)
            elif cmd == "touch":
                return self.cmds.touch(*args)
            elif cmd == "cat":
                return self.cmds.cat(*args)
            elif cmd == "echo":
                return self.cmds.echo(*args)
            elif cmd == "head":
                return self.cmds.head(*args)
            elif cmd == "tail":
                return self.cmds.tail(*args)
            elif cmd == "find":
                return self.cmds.find(*args)
            elif cmd == "tree":
                return self.cmds.tree(*args)
            elif cmd == "date":
                return self.cmds.date()
            elif cmd == "cpu":
                return self.cmds.cpu()
            elif cmd == "memory":
                return self.cmds.memory()
            elif cmd == "ps":
                return self.cmds.ps()
            elif cmd == "help":
                return "\n".join(self.command_list)
            else:
                return f"Error: Command '{cmd}' not found"

        except Exception as e:
            return f"Error executing command: {str(e)}"

    # ----------------------------
    # Autocomplete for Tab key
    # ----------------------------
    def autocomplete(self, text):
        text = text.strip()
        parts = text.split()

        if len(parts) == 0:
            # Empty input, show all commands
            return self.command_list
        elif len(parts) == 1:
            # Autocomplete command names
            return [c for c in self.command_list if c.startswith(parts[0])]
        else:
            # Autocomplete file/folder names
            last = parts[-1]
            try:
                path_dir = os.path.dirname(last) or "."
                prefix = os.path.basename(last)
                full_dir = os.path.abspath(os.path.join(os.getcwd(), path_dir))
                items = os.listdir(full_dir)
                matches = [os.path.join(path_dir, i) for i in items if i.startswith(prefix)]
                return matches
            except Exception:
                return []
