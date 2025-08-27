import paramiko
import os

def ssh_create_folder(host: str, username: str, remote_folder_path: str):
    try:
        home_directory = os.path.expanduser("~")

        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy()) # Be cautious with AutoAddPolicy in production
        
        client.connect(
            hostname=host,
            username=username,
            key_filename=os.path.join(home_directory, '.ssh/id_rsa') # e.g., '~/.ssh/id_rsa'
        )

        # Execute the mkdir command
        command = f'mkdir -p {remote_folder_path}'
        stdin, stdout, stderr = client.exec_command(command)

        # Read output and error (optional)
        print(f"STDOUT: {stdout.read().decode()}")
        print(f"STDERR: {stderr.read().decode()}")

        if stderr.read():
            print(f"Error creating folder: {stderr.read().decode()}")
        else:
            print(f"Folder '{remote_folder_path}' created successfully on {host}")

    except paramiko.AuthenticationException:
        print("Authentication failed. Please check your username and password/key.")
    except paramiko.SSHException as e:
        print(f"SSH connection error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    finally:
        if 'client' in locals() and client:
            client.close()

def ssh_delete_folder(host: str, username: str, remote_folder_path: str):
    try:
        home_directory = os.path.expanduser("~")

        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy()) # Be cautious with AutoAddPolicy in production
        
        client.connect(
            hostname=host,
            username=username,
            key_filename=os.path.join(home_directory, '.ssh/id_rsa') # e.g., '~/.ssh/id_rsa'
        )

        # Execute the mkdir command
        command = f'rm -Rf {remote_folder_path}'
        stdin, stdout, stderr = client.exec_command(command)

        # Read output and error (optional)
        print(f"STDOUT: {stdout.read().decode()}")
        print(f"STDERR: {stderr.read().decode()}")

        if stderr.read():
            print(f"Error creating folder: {stderr.read().decode()}")
        else:
            print(f"Folder '{remote_folder_path}' created successfully on {host}")

    except paramiko.AuthenticationException:
        print("Authentication failed. Please check your username and password/key.")
    except paramiko.SSHException as e:
        print(f"SSH connection error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    finally:
        if 'client' in locals() and client:
            client.close()

def ssh_remote_upload(host: str, username: str, local_file_path: str, remote_file_path: str):
    # Create an SSH client
    client = paramiko.SSHClient()

    # Automatically add the remote host key (use with caution in production)
    # For better security, add host keys manually or retrieve them securely
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    home_directory = os.path.expanduser("~")

    # Connect to the remote server using the private key
    try:
        client.connect(
            hostname=host,
            username=username,
            key_filename=os.path.join(home_directory, '.ssh/id_rsa') # e.g., '~/.ssh/id_rsa'
        )

        # Now you can execute commands or transfer files
        # stdin, stdout, stderr = client.exec_command('ls -l')
        # print(stdout.read().decode())

        sftp_client = client.open_sftp()

        sftp_client.put(local_file_path, remote_file_path)
        print(f"File '{local_file_path}' uploaded to '{remote_file_path}' on {host}")

    except paramiko.AuthenticationException:
        print("Authentication failed. Check your username and key file.")
    except paramiko.SSHException as e:
        print(f"SSH error: {e}")
    except FileNotFoundError as e:
        print(f"FileNotFoundError error: {e}")
    finally:
        sftp_client.close()
        client.close()
    pass
