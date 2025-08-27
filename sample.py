# Sampel for watchdog file monitoring

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time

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

if __name__ == "__main__":
    path_to_watch = "." # Current directory
    event_handler = MyEventHandler()
    observer = Observer()
    observer.schedule(event_handler, path_to_watch, recursive=True)
    observer.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

# Example for typer command
import typer

app = typer.Typer()

@app.command()
def greet(name: str, greeting: str = "Hello"):
    """
    Greets the given name with an optional custom greeting.
    """
    print(f"{greeting}, {name}!")

if __name__ == "__main__":
    app()