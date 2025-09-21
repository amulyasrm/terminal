import os
import shutil
from datetime import datetime

class FileCommands:
    # ----------------------------
    # Protected project files/folders
    # ----------------------------
    PROTECTED = ['core', 'app.py', 'templates', 'static','requirements.txt']
    def __init__(self):
     # Store sandbox root so we cannot leave it
        self.SANDBOX = os.getcwd()

    # ----------------------------
    # Helper: ensure all paths stay inside sandbox
    # ----------------------------
    def safe_path(self, path="."):
        abs_path = os.path.abspath(os.path.join(os.getcwd(), path))
        if not abs_path.startswith(os.getcwd()):
            raise ValueError("Access denied: outside sandbox")
        return abs_path

    # Check if path is protected
    def is_protected(self, path):
        abs_path = os.path.abspath(path)
        for prot in self.PROTECTED:
            if prot in abs_path:
                return True
        return False

    # ----------------------------
    # File/Directory commands
    # ----------------------------
    def ls(self, path="."):
        try:
            path = self.safe_path(path)
            items = os.listdir(path)
            return "\n".join(items)
        except FileNotFoundError:
            return f"Error: Path '{path}' not found"
        except ValueError as ve:
            return str(ve)

    def pwd(self):
        return os.getcwd()

    def cd(self, path):
        try:
            # Resolve relative path
            new_path = os.path.abspath(os.path.join(os.getcwd(), path))
            # Sandbox root
            sandbox_root = os.getcwd().split(os.sep)[0]  # incorrect, we need actual root
            # Correct: store sandbox root when initializing
            sandbox_root = getattr(self, 'SANDBOX', os.getcwd())
             # Ensure we don't go above sandbox
            if not new_path.startswith(sandbox_root):
                new_path = sandbox_root
            os.chdir(new_path)
            return f"Changed directory to {os.getcwd()}"
        except FileNotFoundError:
            return f"Error: Directory '{path}' not found"
        except ValueError as ve:
            return str(ve)

    def mkdir(self, folder):
        try:
            folder = self.safe_path(folder)
            if self.is_protected(folder):
                return f"Error: Cannot create protected folder '{folder}'"
            os.mkdir(folder)
            return f"Folder '{folder}' created"
        except FileExistsError:
            return f"Error: Folder '{folder}' already exists"
        except ValueError as ve:
            return str(ve)

    def rm(self, target):
        try:
            target_path = self.safe_path(target)
            if self.is_protected(target_path):
                return f"Error: Cannot delete protected file/folder '{target}'"
            if os.path.isdir(target_path):
                shutil.rmtree(target_path)
            else:
                os.remove(target_path)
            return f"Removed '{target}'"
        except FileNotFoundError:
            return f"Error: '{target}' not found"
        except ValueError as ve:
            return str(ve)

    def cp(self, src, dest):
        try:
            src_path = self.safe_path(src)
            dest_path = self.safe_path(dest)
            if self.is_protected(src_path) or self.is_protected(dest_path):
                return f"Error: Cannot copy protected file/folder"
            shutil.copy2(src_path, dest_path)
            return f"Copied '{src}' to '{dest}'"
        except FileNotFoundError:
            return f"Error: Source '{src}' not found"
        except ValueError as ve:
            return str(ve)

    def mv(self, src, dest):
        try:
            src_path = self.safe_path(src)
            dest_path = self.safe_path(dest)
            if self.is_protected(src_path) or self.is_protected(dest_path):
                return f"Error: Cannot move protected file/folder"
            shutil.move(src_path, dest_path)
            return f"Moved '{src}' to '{dest}'"
        except FileNotFoundError:
            return f"Error: Source '{src}' not found"
        except ValueError as ve:
            return str(ve)

    def touch(self, filename):
        try:
            filename_path = self.safe_path(filename)
            if self.is_protected(filename_path):
                return f"Error: Cannot create or modify protected file '{filename}'"
            with open(filename_path, "a"):
                os.utime(filename_path, None)
            return f"File '{filename}' created/updated"
        except ValueError as ve:
            return str(ve)

    def cat(self, filename):
        try:
            filename = self.safe_path(filename)
            if self.is_protected(filename):
                return f"Error: Cannot read protected file '{filename}'"
            with open(filename, "r") as f:
                return f.read()
        except FileNotFoundError:
            return f"Error: File '{filename}' not found"
        except ValueError as ve:
            return str(ve)

    def echo(self, *args):
        if len(args) == 0:
            return ""
        if ">" in args:
            idx = args.index(">")
            text = " ".join(args[:idx])
            file = self.safe_path(args[idx + 1])
            if self.is_protected(file):
                return f"Error: Cannot modify protected file '{file}'"
            with open(file, "w") as f:
                f.write(text + "\n")
            return f"Written to '{file}'"
        else:
            return " ".join(args)

    # ----------------------------
    # Extra commands
    # ----------------------------
    def head(self, filename, n=10):
        try:
            filename = self.safe_path(filename)
            n = int(n)
            with open(filename, "r") as f:
                lines = f.readlines()
            return "".join(lines[:n])
        except FileNotFoundError:
            return f"Error: File '{filename}' not found"
        except ValueError:
            return "Error: Invalid number of lines"

    def tail(self, filename, n=10):
        try:
            filename = self.safe_path(filename)
            n = int(n)
            with open(filename, "r") as f:
                lines = f.readlines()
            return "".join(lines[-n:])
        except FileNotFoundError:
            return f"Error: File '{filename}' not found"
        except ValueError:
            return "Error: Invalid number of lines"

    def find(self, keyword, filename):
        try:
            filename = self.safe_path(filename)
            with open(filename, "r") as f:
                lines = f.readlines()
            result = [line for line in lines if keyword in line]
            return "".join(result) if result else f"No matches for '{keyword}'"
        except FileNotFoundError:
            return f"Error: File '{filename}' not found"
        except ValueError as ve:
            return str(ve)

    def tree(self, path="."):
        try:
            path = self.safe_path(path)
            tree_str = ""
            root_len = len(path) + 1
            for root, dirs, files in os.walk(path):
                level = root.replace(path, "").count(os.sep)
                indent = " " * 4 * level
                folder_name = os.path.basename(root)
                tree_str += f"{indent}{folder_name}/\n"
                for f in files:
                    tree_str += f"{indent}    {f}\n"
            return tree_str
        except ValueError as ve:
            return str(ve)

    def date(self):
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
