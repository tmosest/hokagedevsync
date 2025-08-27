import json
import os

home_directory = os.path.expanduser('~')

default_json_object = {
    "default_remote": "alpha.local",
    "repos": [],
    "ignores": []
}

class Config():
    def __init__(self, json_path=os.path.join(home_directory, '.hokagedevsync_config.json')):
        self.json_path = json_path
        self.data = {}

        if os.path.exists(self.json_path) is False:
            with open(json_path, 'w') as f:
                f.write(json.dumps(default_json_object))

        with open(self.json_path, 'r') as file:
            self.data = json.load(file)

    def add_repo(self, repo_path, remote_host, user, rsa, server_path):
        
        self.data["repos"].append({"path": repo_path, "remote": remote_host, "user": user, "rsa": rsa, "server_path": server_path})
        
        with open(self.json_path, 'w') as f:
            f.write(json.dumps(self.data))

    def get_repos(self):
        return self.data["repos"]

    def get_json_path(self):
        return self.json_path
    
    def get_default_remote(self):
        return self.data["default_remote"]
    
    def get_ignores(self):
        return self.data["ignores"]
