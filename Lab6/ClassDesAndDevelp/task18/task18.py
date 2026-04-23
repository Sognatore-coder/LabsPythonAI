import os

class File:
    def __init__(self, name):
        self.name = name
        self.content = ""
    
    def write(self, content):
        self.content = content
    
    def read(self):
        return self.content
    
    def __str__(self):
        return self.name

class Directory:
    def __init__(self, name):
        self.name = name
        self.directories = {}
        self.files = {}
    
    def create_directory(self, path):
        if '/' not in path:
            if path not in self.directories:
                self.directories[path] = Directory(path)
                print(f"Директория «{path}» создана")
                return True
            else:
                print(f"Директория «{path}» уже существует")
                return False
        else:
            parts = path.split('/', 1)
            if parts[0] in self.directories:
                return self.directories[parts[0]].create_directory(parts[1])
            else:
                print(f"Путь не найден: {parts[0]}")
                return False
    
    def list_directory(self, path=""):
        if not path:
            items = list(self.directories.keys()) + list(self.files.keys())
            if items:
                print("Содержимое текущей директории:")
                for item in sorted(items):
                    print(f"  {item}/" if item in self.directories else f"  {item}")
            else:
                print("Директория пуста")
            return
        
        parts = path.split('/', 1)
        if parts[0] in self.directories:
            if len(parts) == 1:
                self.directories[parts[0]].list_directory()
            else:
                self.directories[parts[0]].list_directory(parts[1])
        else:
            print(f"Директория «{parts[0]}» не найдена")
    
    def create_file(self, path, content):
        if '/' not in path:
            self.files[path] = File(path)
            self.files[path].write(content)
            print(f"Файл «{path}» создан и записан")
            return True
        else:
            parts = path.split('/', 1)
            if parts[0] in self.directories:
                return self.directories[parts[0]].create_file(parts[1], content)
            else:
                print(f"Путь не найден: {parts[0]}")
                return False
    
    def read_file(self, path):
        if '/' not in path:
            if path in self.files:
                content = self.files[path].read()
                print(f"Содержимое файла «{path}»: {content}")
                return content
            else:
                print(f"Файл «{path}» не найден")
                return None
        else:
            parts = path.split('/', 1)
            if parts[0] in self.directories:
                return self.directories[parts[0]].read_file(parts[1])
            else:
                print(f"Путь не найден: {parts[0]}")
                return None

class FileSystem:
    def __init__(self):
        self.root = Directory("")
    
    def execute_command(self, command):
        parts = command.split(maxsplit=1)
        cmd = parts[0].lower()
        
        if cmd == "mkdir" and len(parts) > 1:
            self.root.create_directory(parts[1])
        
        elif cmd == "ls":
            if len(parts) > 1:
                self.root.list_directory(parts[1])
            else:
                self.root.list_directory()
        
        elif cmd == "write" and len(parts) > 1:
            file_parts = parts[1].split(maxsplit=1)
            if len(file_parts) == 2:
                self.root.create_file(file_parts[0], file_parts[1])
            else:
                print("Использование: write <путь> <содержимое>")
        
        elif cmd == "read" and len(parts) > 1:
            self.root.read_file(parts[1])
        
        elif cmd == "exit":
            return False
        
        else:
            print("Неизвестная команда. Доступные команды: mkdir, ls, write, read, exit")
        
        return True

fs = FileSystem()

print("Файловая система запущена. Команды: mkdir <путь>, ls [путь], write <путь> <содержимое>, read <путь>, exit")

while True:
    command = input("\n> ")
    if not fs.execute_command(command):
        break