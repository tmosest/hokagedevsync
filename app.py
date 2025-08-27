from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time
import typer
import json
import os

current_directory = os.getcwd()

class Config():
    def __init__(self, json_path=os.path.join(current_directory, 'config.json')):
        self.json_path = json_path
        self.repos = []

        with open(json_path, 'r') as file:
            data = json.load(file)

        self.repos = data["repos"]

    def get_repos(self):
        return self.repos

    def get_json_path(self):
        return self.json_path
    
class HokageApp():
    def __init__(self, config_path):
        self.config = Config(config_path)
        pass
    
    def get_config(self):
        return self.config

class MyEventHandler(FileSystemEventHandler):
    def on_modified(self, event):
        if not event.is_directory:
            print(f"File modified: {event.src_path}")

    def on_created(self, event):
        if not event.is_directory:
            print(f"File created: {event.src_path}")

    def on_deleted(self, event):
        if not event.is_directory:
            print(f"File deleted: {event.src_path}")

    def on_moved(self, event):
        if not event.is_directory:
            print(f"File moved: {event.src_path} to {event.dest_path}")

# Start Typer Stuff
app = typer.Typer()

@app.command("init")
def init(path: str):
    """
    Add this location to the list of folders to watch when running.
    """
    os =  os.getcwd()

@app.command()
def start(name: str, greeting: str = "Hello"):
    """
    Greets the given name with an optional custom greeting.
    """
    print(f"{greeting}, {name}!")

if __name__ == "__main__":
    # path_to_watch = "." # Current directory
    # print(f"Watching {path_to_watch}")
    # event_handler = MyEventHandler()
    # observer = Observer()
    # observer.schedule(event_handler, path_to_watch, recursive=True)
    # observer.start()
    # try:
    #     while True:
    #        time.sleep(1)
    #  except KeyboardInterrupt:
    #    observer.stop()
    # observer.join()
    if __name__ == "__main__":
        app()