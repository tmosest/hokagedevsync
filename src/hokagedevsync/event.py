import os
from watchdog.events import FileSystemEventHandler

from .ssh import ssh_create_folder, ssh_delete_folder, ssh_remote_upload

def get_all_directories_recursive(start_path):
    """
    Recursively gets all directory paths within a given start_path.

    Args:
        start_path (str): The path of the directory to start searching from.

    Returns:
        list: A list of absolute paths to all directories found.
    """
    directory_paths = []
    for root, dirs, files in os.walk(start_path):
        # 'root' is the current directory being walked
        # 'dirs' is a list of subdirectories in 'root'
        # 'files' is a list of files in 'root'
        for d in dirs:
            directory_paths.append(os.path.join(root, d))
    return directory_paths

def list_all_files_recursively(directory_path):
    """
    Lists the full paths of all files within a directory and its subdirectories.

    Args:
        directory_path (str): The path to the starting directory.

    Returns:
        list: A list of full file paths.
    """
    file_paths = []
    for root, _, files in os.walk(directory_path):
        for file in files:
            full_path = os.path.join(root, file)
            file_paths.append(full_path)
    return file_paths

class SyncEventHandler(FileSystemEventHandler):
    def __init__(self, repo_data, ignores=[]):
        self.repo_data = repo_data
        self.ignores = ignores
        # Create project directory on the remote server.
        self.delete_folder(self.get_server_path())
        self.create_folder(self.get_server_path())
        # Create folders
        for path in get_all_directories_recursive(self.get_client_path()):
            found = any(element in path for element in self.ignores)
            if found:
                print(f"Skipped adding {path} on remote host")
                continue
            print(f"Adding {path} on remote host")
            self.create_folder(path=path)
        # Create files
        for path in list_all_files_recursively(self.get_client_path()):
            found = any(element in path for element in self.ignores)
            if found:
                print(f"Skipped adding on remote host {path}")
                continue
            self.remote_add(path=path)

    def create_folder(self, path):
        ssh_create_folder(host=self.get_remote(), username=self.get_username(), remote_folder_path=path.replace(self.get_client_path(), self.get_server_path()))

    def delete_folder(self, path):
        ssh_delete_folder(host=self.get_remote(), username=self.get_username(), remote_folder_path=path.replace(self.get_client_path(), self.get_server_path()))
    
    def get_client_path(self):
        return self.repo_data["path"]

    def get_server_path(self):
        return self.repo_data["server_path"]

    def get_remote(self):
        return self.repo_data["remote"]
    
    def get_username(self):
        return self.repo_data["user"]

    def remote_delete(self, path):
        print(f"Uploading file {path} to {self.get_remote()}")

    def remote_add(self, path):
        ssh_remote_upload(host=self.get_remote(), username=self.get_username(), local_file_path=path, remote_file_path=path.replace(self.get_client_path(), self.get_server_path()))
        print(f"Uploaded file {path} to {self.get_remote()}")

    def on_modified(self, event):
        if not event.is_directory:
            print(f"File modified: {event.src_path}")
            self.remote_add(event.src_path)

    def on_created(self, event):
        if not event.is_directory:
            print(f"File created: {event.src_path}")
            self.remote_add(event.src_path)

    def on_deleted(self, event):
        if not event.is_directory:
            print(f"File deleted: {event.src_path}")
            self.remote_add(event.src_path)

    def on_moved(self, event):
        if not event.is_directory:
            print(f"File moved: {event.src_path} to {event.dest_path}")
            self.remote_delete(event.src_path)
            self.remote_add(event.dest_path)