import os
import time
import typer
from typing_extensions import Annotated
from watchdog.observers import Observer

from .config import Config
from .event import SyncEventHandler

class HokageDevSync():

    def __init__(self):
        self.config = Config()
        pass

    def help(self):
        """
        Prints a help messsage
        """
        print("This program keeps local files in sync with remote hosts for easier development experience")

    def init(self, 
        remote_host: Annotated[str, typer.Argument(help="The remote host that we are syncing these files too")] = None,
        remote_path: Annotated[str, typer.Argument(help="File path to upload on the remote host")] = None,
        user: Annotated[str,  typer.Argument(help="Login for remote host it defaults to current username")] = None,
        rsa: Annotated[str,  typer.Argument(help="The public key for loggin in")] = None):
        """
        Add this location to the list of folders to watch when running.
        """
        current_directory = os.getcwd()
        home_directory = os.path.expanduser("~")

        if remote_host is None:
            remote_host = self.config.get_default_remote()

        if user is None:
            user = os.path.basename(home_directory)
            print(f"User name is {user}")

        if remote_path is None:
            directory_name = os.path.basename(current_directory)
            remote_path = f"/home/{user}/{directory_name}"

        if rsa is None:
            rsa = os.path.join(home_directory, '.ssh/id_rsa') # e.g., '~/.ssh/id_rsa'

        self.config.add_repo(repo_path=current_directory, remote_host=remote_host, user=user, rsa=rsa, server_path=remote_path)

        print(f"Added folder path: {current_directory}; remote: {user}@{remote_host} -> {remote_path}; rsa file: {rsa} to sync list")
        pass

    def run(self):
        """
        Runs the file manager and keeps everything in sync.
        """
        for repo_data in self.config.get_repos():
            path_to_watch = repo_data["path"]
            remote_address = repo_data["remote"]

            event_handler = SyncEventHandler(repo_data=repo_data, ignores=self.config.get_ignores())
            observer = Observer()
            observer.schedule(event_handler, path_to_watch, recursive=True)
        
        observer.start()
        
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            observer.stop()
        
        observer.join()
        pass
            

hokage_dev_sync_instance = HokageDevSync()
