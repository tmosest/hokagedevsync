# Hokage Dev Sync

This tool makes it easy to sync to a remote host and ssh files over.
Note we will need to have password-less ssh to make this easier.

# Commands

This section contains the code needed for development and getting started with the program.

## Setup

source ~/.venv/bin/activate

pip3 install -r requirements.txt

pipx install . --verbose --force

## hokagedevsync

### hokagedevsync init <remote>

Add this current folder to config file.

### hokagedevsync run

Reads config file and then monitor local files and sync them to respecting files on remote servers.

### Useful Random Commands

ssh-copy-id username@remote_server_ip

sudo chown -R username:username /home/username/.ssh
sudo chmod 0700 /home/username/.ssh
sudo chmod 0600 /home/username/.ssh/authorized_keys

# Examples

hokagedevsync init 192.168.1.55

## Checking

cat ~/.hokagedevsync_config.json

Example output:

{"default_remote": "alpha.local", "repos": [{"path": "~/Projects/hokagedevsync", "remote": "alpha.local"}], "ignores": []}      

# Sources

- [Command Line Tool](https://packaging.python.org/en/latest/guides/creating-command-line-tools/)



