import time
import os
import json
from json.decoder import JSONDecodeError
import hashlib
import secrets
import hmac
from getpass import getpass



def boot_system():
    print("========================================")
    print("PyOS v1.0")
    print("========================================")
    print()
    time.sleep(0.3)
    print("[BOOT] Initializing PyOS...")
    time.sleep(0.3)
    print("[BOOT] Loading virtual kernel...")
    time.sleep(0.3)
    print("[BOOT] Checking virtual memory...")
    time.sleep(0.3)
    print("[BOOT] Initializing file system...")
    time.sleep(0.3)
    print("[BOOT] Starting terminal...")
    time.sleep(0.3)
    print()
    time.sleep(0.3)
    print("[SUCCESS] PyOS booted successfully!")
    print()


def welcome_screen():
    print("Welcome to PyOS v1.0")

def terminal(file_system,username,users):
    history=[]
    current_directory = "/home/"+username
    switched =False
    while True:
        if switched:
            current_directory = "/home/"+username
        
        message=username+"@pyos>"
        try:
            user_input = input(message)
        except (KeyboardInterrupt, EOFError):
            print("\n[INFO] Shutting down PyOS...")
            save_file_system(file_system)
            save_users(users)
            break
        stripped_user_input= user_input.strip()

        if stripped_user_input =="":
            continue

        history.append(stripped_user_input)
        command,arguments = parse_command(stripped_user_input)
        if not can_access_path(file_system, current_directory, username):
            print("[ACCESS DENIED]")
            current_directory = "/home/" + username
            continue
        try:
            should_shutdown, current_directory, new_username, switched = execute_command(
                command, arguments, history, file_system,
                current_directory, username, users
            )
        except (KeyError, ValueError, IndexError, TypeError) as e:
            print(f"[ERROR] {type(e).__name__}: {e}")
            continue
        username = new_username
        save_file_system(file_system)
        save_users(users)
        if should_shutdown == True :
            break



def parse_command(user_input):

    stripped_user_input = user_input.strip()
    words = stripped_user_input.split()
    if  len(words)==0 :
        command=""
        arguments=[]
        return command,arguments
    
    command = words[0]
    arguments = words[1:]

    return command,arguments


def execute_command(command, arguments,history,file_system,current_directory,username,users):

    should_shutdown = False
    switched=False
    message=""
    for argument in arguments :
        message=message+argument+" "
    if not check_permission(users, username, command):
        print(f"[ACCESS DENIED] You do not have permission to execute '{command}'" )
        return should_shutdown,current_directory,username,switched


    
    if command =="help":
        help()
        return should_shutdown,current_directory,username,switched
    elif command =="echo":
        echo(message)
        return should_shutdown,current_directory,username,switched
    elif command =="clear":
        clear()
        return should_shutdown,current_directory,username,switched
    elif command =="shutdown":
        should_shutdown=shutdown(file_system,users)
        return should_shutdown,current_directory,username,switched
    elif command =="history":
        show_history(history)
        return should_shutdown,current_directory,username,switched
    elif command =="tree":
        tree(file_system,username)
        return should_shutdown,current_directory,username,switched
    elif command =="pwd":
        pwd(current_directory)
        return should_shutdown,current_directory,username,switched
    elif command =="ls":
        ls(file_system, current_directory,username,arguments)
        return should_shutdown,current_directory,username,switched
    elif command =="mkdir":
        mkdir(file_system, current_directory, arguments,username)
        return should_shutdown,current_directory,username,switched
    elif command=="cd":
        current_directory=cd(file_system, current_directory, arguments,username)
        return should_shutdown,current_directory,username,switched
    elif command=="touch":
        touch(file_system, current_directory, arguments,username)
        return should_shutdown,current_directory,username,switched
    elif command=="write":
        write(file_system, current_directory, arguments,username)
        return should_shutdown,current_directory,username,switched
    elif command=="cat":
        cat(file_system, current_directory, arguments,username)
        return should_shutdown,current_directory,username,switched
    elif command=="rm":
        rm (file_system, current_directory, arguments,username)
        return should_shutdown,current_directory,username,switched
    elif command=="rmdir":
        rmdir (file_system, current_directory, arguments,username,users)
        return should_shutdown,current_directory,username,switched
    elif command=="cp":
        cp(file_system, current_directory, arguments,username)
        return should_shutdown,current_directory,username,switched
    elif command=="mv":
        mv(file_system, current_directory, arguments,username)
        return should_shutdown,current_directory,username,switched
    elif command=="deluser":
        deluser(users, username, arguments,file_system)
        return should_shutdown,current_directory,username,switched
    elif command=="adduser":
        adduser(users, username, arguments,file_system)
        return should_shutdown,current_directory,username,switched
    elif command=="users":
        list_users(users)
        return should_shutdown,current_directory,username,switched
    elif command =="passwd":
        passwd(users, username, arguments)
        return should_shutdown,current_directory,username,switched
    elif command=="su":
        username,switched= su(users, username, arguments)
        return should_shutdown,current_directory,username,switched
    elif command=="whoami":
        whoami(username)
        return should_shutdown,current_directory,username,switched
    elif command=="stat":
        stat(file_system, current_directory, arguments, username)
        return should_shutdown,current_directory,username,switched
    elif command=="chown":
        chown(file_system, current_directory, arguments, username, users)
        return should_shutdown,current_directory,username,switched
    elif command=="chmod":
        chmod(file_system, current_directory, arguments, username)
        return should_shutdown,current_directory,username,switched
    elif command=="grep":
        grep(file_system, current_directory, arguments, username)
        return should_shutdown,current_directory,username,switched
    elif command=="find":
        find(file_system, current_directory, arguments, username)
        return should_shutdown,current_directory,username,switched
    elif command=="head":
        head(file_system, current_directory, arguments, username)
        return should_shutdown,current_directory,username,switched
    elif command=="tail":
        tail(file_system, current_directory, arguments, username)
        return should_shutdown,current_directory,username,switched
    elif command=="wc":
        wc(file_system, current_directory, arguments, username)
        return should_shutdown,current_directory,username,switched
    elif command=="append":
        append(file_system, current_directory, arguments, username)
        return should_shutdown,current_directory,username,switched
    else:
        print("command not found:", command)
        return should_shutdown,current_directory,username,switched

def help():
    print()
    print("Available commands:")
    print()
    print("help       Show available commands")
    print("echo       Print a message")
    print("clear      Clear the terminal")
    print("shutdown   Shut down PyOS")
    print("history    Show history of cammands")
    print("pwd        Print current working directory")
    print("tree       Show virtual file system")
    print("ls         Show content of current directory ")
    print("mkdir      Make directory")
    print("cd         Change directory")
    print("touch      Create a file")
    print("write      Write into a file")
    print("cat        Display the content of a file")
    print("rm         Delete a file")
    print("rmdir      Delete a directory")
    print("cp         Copy a file")
    print("mv         Move a file")
    print("adduser    Add a user")
    print("deluser    Delete a user")
    print("users      List users")
    print("passwd     Change your password")
    print("su         Switch user")
    print("whoami     Identify user")
    print("stat       Show entry info")
    print("chown      Change owner")
    print("chmod      Change file permissions")
    print("grep       Search for text inside files")
    print("find       Search for files")
    print("head       Print first n lines of a file")
    print("tail       Print last n lines of a file")
    print("wc         Count words, lines and characters")
    print("append     Append to exisitng content")



def echo(message):
    print(message)


def clear():
    os.system("cls" if os.name == "nt" else "clear")



def shutdown(file_system,users):
    print("Shutting down PyOS...")
    save_file_system(file_system)
    save_users(users)
    return True

def show_history(history):
    for position,command in enumerate(history,start=1):
        print(position, command)


def create_file_system():



    folders = {
        "/":{
            "type": "directory",
            "owner": "admin",
            "permissions": {
                "read": True,
                "write": True,
                "execute": True
            },
            "children": {
                "home":{
                    "type": "directory",
                    "owner": "admin",
                    "permissions": {
                        "read": True,
                        "write": True,
                        "execute": True
                    },
                    "children":{
                        "admin":{
                            "type": "directory",
                            "owner": "admin",
                            "permissions": {
                                "read": True,
                                "write": True,
                                "execute": True
                            },
                            "children":{}
                        },
                        "guest":{
                            "type": "directory",
                            "owner": "guest",
                            "permissions": {
                                "read": True,
                                "write": True,
                                "execute": True
                            },
                            "children":{}
                        }
                    }
                },
                "bin":{
                    "type": "directory",
                    "owner": "admin",
                    "permissions": {
                        "read": True,
                        "write": True,
                        "execute": True
                    },
                    "children":{}
                },
                "etc":{
                    "type": "directory",
                    "owner": "admin",
                    "permissions": {
                        "read": True,
                        "write": True,
                        "execute": True
                    },
                    "children":{}
                },
                "tmp":{
                    "type": "directory",
                    "owner": "admin",
                    "permissions": {
                        "read": True,
                        "write": True,
                        "execute": True
                    },
                    "children":{}
                }
            }
        }
    }
    return folders

def tree(file_system, username, depth=0):
    for entry, data in file_system.items():

        if username != "admin" and entry not in ("/", "home"):
            if not has_permission(username, data, "read"):
                continue

        print("     " * depth + entry)

        if data["type"] == "directory":
            if entry in ("/", "home") or has_permission(
                username, data, "execute"
            ):
                tree(data["children"], username, depth + 1)


def pwd(current_directory):
    print(current_directory)


def ls(file_system, current_directory,username,arguments):

    if len(arguments)>1:
        print("[ERROR] only 0 or one argument are accepted")
        return
    if len(arguments)==1:
        if arguments[0] not in ("-l","-la","-a"):
            print("[ERROR] undefined argument")
            return
    temp_dict = get_directory(file_system,current_directory)

    if not  has_permission(username, temp_dict, "read"):
        print("[ACCESS DENIED]")
        return
    for entry in temp_dict["children"]:

        if len(arguments)==1:
            if temp_dict["children"][entry]["type"]=="directory":
                type_string="d"
            else:
                type_string="-"

            if temp_dict["children"][entry]["permissions"]["read"]:
                read_string="r"
            else:
                read_string="-"

            if temp_dict["children"][entry]["permissions"]["write"]:
                write_string="w"
            else:
                write_string="-"

            if temp_dict["children"][entry]["permissions"]["execute"]:
                execute_string="x"
            else:
                execute_string="-"
            if arguments[0]=="-l":
                if entry.startswith(".") :
                    continue
                final_string =type_string+read_string+write_string+execute_string+" "+temp_dict["children"][entry]["owner"]
                print(final_string,entry)
            elif arguments[0]=="-a":
                print(entry)
            else:
                final_string =type_string+read_string+write_string+execute_string+" "+temp_dict["children"][entry]["owner"]
                print(final_string,entry)
                
        else:
            if entry.startswith(".") :
                continue
            print(entry)

    
def mkdir(file_system, current_directory, arguments,username):
    if len(arguments)==0:
        print("missing directory name error")
        return
    elif len(arguments)==1:
        entry = arguments[0].strip()
        if not is_valid_name(entry):
            print("[ERROR] invalid argument name")
            return
        temp_dict = get_directory(file_system,current_directory)
        if not has_permission(username,temp_dict, "write"):
            print("[ACCESS DENIED]")
            return
        for element in temp_dict["children"]:
            if element== entry :
                print("Error: Directory already exists.")
                return
        temp_dict["children"][entry]={
                                        "type": "directory",
                                        "owner": username,
                                        "permissions": {
                                            "read": True,
                                            "write": True,
                                            "execute": True
                                        },
                                        "children": {}
        }
        print(f"Directory '{entry}' created.")
    else:
        print("error: exactly one name required")
        return


def cd(file_system, current_directory, arguments,username):

      

    if len(arguments) > 1 :
        print("error: exactly one name required")
        return current_directory 
    if len(arguments)==0:
        print("missing arguments")
        return current_directory

    destination = arguments[0].strip()
    abs_path=resolve_path(current_directory, destination)

    try:
        temp_dict = get_directory(file_system,abs_path)
    except KeyError:
        print("directory does not exist ")
        return current_directory

    if not can_access_path(file_system, abs_path, username):
        print("[ACCESS DENIED]")
        return current_directory


    if not temp_dict["type"]=="directory":
        print("Error: Not a directory.")
        return current_directory



    return abs_path



def get_directory(file_system, current_directory):
    if current_directory=="/":
        return file_system["/"]
    parts = current_directory.strip("/").split("/")
    temp_dict = file_system["/"]
    for i in range (0,len(parts)):

        temp_dict = temp_dict["children"][parts[i]]
    return temp_dict



def touch(file_system, current_directory, arguments,username):
    if len(arguments)==0:
        print("missing file name error")
        return
    elif len(arguments)==1:
        entry = arguments[0].strip()
        if not is_valid_name(entry):
            print("[ERROR] invalid entry name")
            return
        temp_dict = get_directory(file_system,current_directory)
        if not has_permission(username,temp_dict, "write"):
            print("[ACCESS DENIED]")
            return
        for element in temp_dict["children"]:
            if element== entry :
                print("Error: File already exists.")
                return
        temp_dict["children"][entry]={
                                    "type": "file",
                                    "owner": username,
                                    "permissions": {
                                        "read": True,
                                        "write": True,
                                        "execute": False
                                    },
                                    "content": ""
        }
        print(f"file '{entry}' created.")
    else:
        print("error: exactly one name required")
        return

def write(file_system, current_directory, arguments,username):

    if len(arguments)< 2 :
        print("missing arguments")
        return

    file_name=arguments[0]

    temp_dict = get_directory(file_system,current_directory)



    if file_name not in temp_dict["children"] :
        print("file name not found")
        return
    
    if  temp_dict["children"][file_name]["type"] =="directory":
        print("The target must be a file, not a directory.")
        return
    
    if not has_permission(username,temp_dict["children"][file_name], "write"):
        print("[ACCESS DENIED]")
        return



    parts =arguments[1:]
    content=" ".join(parts)
    temp_dict["children"][file_name]["content"]=content
    print(f"file '{file_name}' updated.")


def cat(file_system, current_directory, arguments,username):

        
    if len(arguments) != 1 :
        print("missing arguments")
        return
    

    file_name=arguments[0]

    temp_dict = get_directory(file_system,current_directory)

    
    if file_name not in temp_dict["children"] :
        print("file name not found")
        return
    

    if temp_dict["children"][file_name]["type"] =="directory" :
        print("The target must be a file, not a directory.")
        return

    if not  has_permission(username, temp_dict["children"][file_name], "read"):
        print("[ACCESS DENIED]")
        return

    message =temp_dict["children"][file_name]["content"]
    print(message)

def rm (file_system, current_directory, arguments,username):
    if len(arguments)==0:
        print("missing file name error")
        return
    elif len(arguments)==1:
        entry = arguments[0].strip()
        temp_dict = get_directory(file_system,current_directory)
        if entry not in temp_dict["children"]:
            print("file does not exist ")
            return
        if temp_dict["children"][entry]["type"] =="directory" :
            print("Error: Not a file.")
            return
        if not has_permission(username,temp_dict, "write"):
            print("[ACCESS DENIED]")
            return
        if not has_permission(username,temp_dict["children"][entry], "write"):
            print("[ACCESS DENIED]")
            return

        del temp_dict["children"][entry]
        print(f"file '{entry}' deleted.")
    else:
        print("error: exactly one name required")
        return


def rmdir (file_system, current_directory, arguments,username,users):
    if len(arguments)==0:
        print("missing file name error")
        return
    elif len(arguments)==1:
        entry = arguments[0].strip()
        temp_dict = get_directory(file_system,current_directory)
        if entry not in temp_dict["children"]:
            print("directory does not exist ")
            return
        if temp_dict["children"][entry]["type"] =="file":
            print("Error: Not a directory.")
            return
        if not has_permission(username,temp_dict, "write"):
            print("[ACCESS DENIED]")
            return
        if not has_permission(username,temp_dict["children"][entry], "write"):
            print("[ACCESS DENIED]")
            return
        if len(temp_dict["children"][entry]["children"])!= 0:
            print("directory is not empty !")
            return
        if current_directory == "/home" and entry in users:
            print("cannot delete a folder of an existing user ")
            return
        if current_directory =="/" and entry=="home":
            print("cannot delete home directory ")
            return
        del temp_dict["children"][entry]
        print(f"directory '{entry}' deleted.")
    else:
        print("error: exactly one name required")
        return


def cp(file_system, current_directory, arguments,username):
    if not len(arguments) == 2 :
        print("there have to be exactly 2 arguments")
        return

    source_file=arguments[0]
    temp_dict=get_directory(file_system,current_directory)

    if source_file not in temp_dict["children"]:
        print("the source file does not exist")
        return



    if temp_dict["children"][source_file]["type"] =="directory":
        print("first argument must be a file")
        return

    if not has_permission(username,temp_dict["children"][source_file], "read"):
        print("[ACCESS DENIED]")
        return

    destination_path = resolve_path(
    current_directory, arguments[1]
    )

    if not can_access_path(file_system, destination_path, username):
        print("[ACCESS DENIED]")
        return
 
    try:
        destination = get_directory(file_system, resolve_path(current_directory,arguments[1]))
    except KeyError:
        print("destination directory does not exist")
        return
    
    if destination["type"] =="file":
        print("second argument must be a directory")
        return

    if not has_permission(username,destination, "write"):
        print("[ACCESS DENIED]")
        return

    if source_file in destination["children"]:
        print("can not overwrite existing file ")
        return

    file_content=temp_dict["children"][source_file]["content"]

    destination["children"][source_file]={
        "type":"file",
        "owner":username,
        "permissions": {
            "read": True,
            "write": True,
            "execute": False
        },
        "content":file_content
    }
    print(f"file '{source_file}' copied.")
    

def mv(file_system, current_directory, arguments,username):
    if not len(arguments) == 2 :
        print("there have to be exactly 2 arguments")
        return

    source_file=arguments[0]
    temp_dict=get_directory(file_system,current_directory)

    if source_file not in temp_dict["children"]:
        print("the source file does not exist")
        return

    if temp_dict["children"][source_file]["type"] =="directory":
        print("first argument must be a file")
        return

    if not has_permission(username,temp_dict, "write"):
        print("[ACCESS DENIED]")
        return
    
    if not has_permission(username,temp_dict["children"][source_file], "write"):
        print("[ACCESS DENIED]")
        return

    destination_path = resolve_path(
    current_directory, arguments[1]
    )

    if not can_access_path(file_system, destination_path, username):
        print("[ACCESS DENIED]")
        return
    
    try:
        destination = get_directory(file_system, resolve_path(current_directory,arguments[1]))
    except KeyError:
        print("destination directory does not exist")
        return

    if destination["type"] =="file":
        print("second argument must be a directory")
        return

    if not has_permission(username,destination, "write"):
            print("[ACCESS DENIED]")
            return


    if source_file in destination["children"]:
        print("can not overwrite existing file ")
        return

    file_content=temp_dict["children"][source_file]["content"]
    permissions = temp_dict["children"][source_file]["permissions"]
    destination["children"][source_file]={
        "type":"file",
        "owner":temp_dict["children"][source_file]["owner"],
        "permissions": permissions,
        "content":file_content
    }
    del temp_dict["children"][source_file]
    print(f"file '{source_file}' moved.")    


def resolve_path(current_directory, path):
    if  path.startswith("/")  :
        start=[]
    else :
        if current_directory =="/":
            start=[]
        else : 
            start= current_directory.strip("/").split("/")

    parts = path.strip("/").split("/")
    for i in range(0,len(parts)):
        if parts[i]=="." or parts[i]=="":
            continue

        elif parts[i]=="..":
            if not len(start)==0:
                start.pop()

        else:
            start.append(parts[i])

    if len(start)==0:
        absolute_path="/"
        return absolute_path

    absolute_path="/"+"/".join(start)
    return absolute_path


def create_users():
    users = {
        "admin": {
            "password": hash_password("admin123"),
            "role": "admin"
        },
        "guest": {
            "password": hash_password("guest123"),
            "role": "guest"
        }
    }
    return users
    

def login(users):
    print("================================")
    print("       PyOS LOGIN SYSTEM")
    print("================================")
    attempts=0
    while(attempts < 3):
        username=input("enter the username: ")
        if username in users:
            password = getpass("enter the password: ")
            if verify_password(password, users[username]["password"]):
                return username
            else :
                attempts=attempts+1
                print(" wrong password . you have now ",3-attempts,"attempts")
        else:
            print("username does not exist")
            attempts=attempts+1
            print(" wrong username . you have now ",3-attempts,"attempts")
                

    return None

def check_permission(users, username, command):


    if users[username]["role"]=="admin":
        return True
    else:
        if command=="deluser" or command=="adduser" or command =="users" :
            return False
        else:
            return True

def adduser(users, username, arguments,file_system):

    if not len(arguments)== 1:
        print("[ERROR] Exactly one username required.")
        return

    new_username = arguments[0]
    if not is_valid_name(new_username):
        print("[ERROR] invalid  username")
        return

    if new_username in file_system["/"]["children"]["home"]["children"]:
        print("cannot add user because there is a folder with the same name as the username")
        return
    if new_username in users :
        print("[ERROR] User already exists.")
        return
    new_password = getpass("Enter the password: ")
    if len(new_password) ==0:
        print("cannot have empty passwords !")
        return
    users[new_username]={
        "password":hash_password(new_password),
        "role": "guest"
    }
    file_system["/"]["children"]["home"]["children"][new_username]={
        "type":"directory",
        "owner":new_username,
        "permissions": {
            "read": True,
            "write": True,
            "execute": True
        },
        "children":{}
    }

    
    print(f" [SUCCESS] user '{new_username}' created.") 

def deluser(users, username, arguments,file_system):



    if not len(arguments)== 1:
        print("[ERROR] Exactly one username required.")
        return
    
    old_username = arguments[0]
    if old_username =="admin":
        print("[ERROR] Cannot delete the admin account.")
        return

    if  not old_username in users :
        print("[ERROR] User does not  exists.")
        return
    
    if old_username not in file_system["/"]["children"]["home"]["children"]:
        print("directory was manually deleted")
        return
    
    if file_system["/"]["children"]["home"]["children"][old_username]["type"]=="file":
        print("the directory was changed into a file manually !")
        return
    
    if file_system["/"]["children"]["home"]["children"][old_username]["children"] != {}:
        print("direcory of the user is not empty . cannot delete user")
        return
    
    del users[old_username]
    del file_system["/"]["children"]["home"]["children"][old_username]
    print(f" [SUCCESS] user '{old_username}' deleted.") 

def list_users(users): 
    print("USERNAME        ROLE")
    print("---------------------")
    for user in users :
        print(user,"         ",users[user]["role"])


def passwd(users, username, arguments):

    if len(arguments) != 0:
        print("[ERROR] this command has no arguments")
        return

    current_password = getpass("Enter your current password: ")

    if not verify_password(current_password, users[username]["password"]):
        print("Wrong password. Change denied.")
        return

    new_password = getpass("Enter your new password: ")

    if len(new_password) == 0:
        print("Cannot have empty passwords!")
        return

    confirmed_password = getpass("Enter your new password again: ")

    if confirmed_password != new_password:
        print("Passwords do not match. Change denied.")
        return

    users[username]["password"] = hash_password(new_password)

    print("[SUCCESS] Password changed.")

def su(users, username, arguments):

    switched=False
    if not len(arguments)==1:
        print("[ERROR] this command has only one argument")
        return username,switched

    target_user=arguments[0]

    if target_user not in users:
        print("[ERROR] user does not exist")
        return username,switched
    
    target_password = getpass("Enter the password: ")

    if not verify_password(target_password, users[target_user]["password"]):
        print("Wrong password!")
        return username,switched
    switched=True
    print(f"[SUCCESS] Switched to user '{target_user}'.")

    return target_user,switched

def save_users(users):
    try:
        with open("users.json.tmp","w") as f:
            json.dump(users,f)

        os.replace("users.json.tmp", "users.json")

    except IOError as e :
        print("File error:", e)
    except TypeError as e :
        print("type error:", e)


def save_file_system(file_system):

    try:
        with open("filesystem.json.tmp","w") as f:
            json.dump(file_system,f)

        os.replace("filesystem.json.tmp", "filesystem.json")
    except IOError as e :
        print("File error:", e)
    except TypeError as e :
        print("type error:", e)

def load_users():
    try:
        with open("users.json", "r") as f:
            users = json.load(f)

        if not validate_users(users):
            print("[ERROR] Invalid user data.")
            raise SystemExit(1)

        migrated = False

        for username, data in users.items():

            if not is_password_hashed(data["password"]):
                data["password"] = hash_password(data["password"])
                migrated = True

        if migrated:
            save_users(users)
            print("[INFO] Password migration completed in memory.")

        return users

    except FileNotFoundError:
        print("[INFO] Creating default users.")
        return create_users()

    except json.JSONDecodeError:
        print("[ERROR] User data is corrupted.")
        raise SystemExit(1)

    except IOError as e:
        print("[ERROR] Cannot load users:", e)
        raise SystemExit(1)

def load_file_system():
    try:
        with open("filesystem.json", "r") as f:
            file_system = json.load(f)

        if not validate_file_system(file_system):
            print("[ERROR] Invalid filesystem structure.")
            print("[ERROR] Startup aborted to prevent data loss.")
            raise SystemExit(1)

        return file_system

    except FileNotFoundError:
        print("[INFO] Creating a new filesystem.")
        return create_file_system()

    except json.JSONDecodeError:
        print("[ERROR] Filesystem JSON is corrupted.")
        raise SystemExit(1)

    except IOError as e:
        print("[ERROR] Cannot load filesystem:", e)
        raise SystemExit(1)

def whoami(username):
    print(username)


def has_permission(username, target, permission):

    if not target :
        print("target does not exist ")
        return False

    if  not (target["type"] == "file" or target["type"] == "directory"):
        print("target must be a file or a directory")
        return False
    if permission != "read" and permission != "write" and permission != "execute" :
        print("permission is not defined")
        return False
    if username =="admin":
        return True
    if target["owner"]==username and target["permissions"][permission]:
        return True
    return False
    
def stat(file_system, current_directory, arguments, username):

    if not len(arguments)==1:
        print("only one argument is accepted")
        return

    entry = arguments[0]
    temp_dict=get_directory(file_system,current_directory)
    if entry not in temp_dict["children"]:
        print("file not found")
        return
    if not has_permission(username, temp_dict["children"][entry], "read"):
        print("[ACCESS DENIED]")
        return

    entry_type = temp_dict["children"][entry]["type"]
    entry_owner = temp_dict["children"][entry]["owner"]

    print("Name: ",entry)
    print("Type: ",entry_type)
    print("Owner: ",entry_owner)

def chown(file_system, current_directory, arguments, username, users):

    if not len(arguments)==2:
        print(" you must enter exactly two arguments")
        return

    if not users[username]["role"]=="admin":
        print("[ACCESS DENIED]")
        return

    new_owner=arguments[0]
    target=arguments[1]

    if new_owner not in users:
        print("new owner does not exist")
        return
    
    temp_dict =get_directory(file_system,current_directory)

    if target not in temp_dict["children"]:
        print("entry does not  exist in this directory")
        return
    temp_dict["children"][target]["owner"]=new_owner
    print(f"Ownership of '{target}' changed to '{new_owner}'")

def migrate_permissions(file_system): 
    entry=file_system["/"]
    if "permissions" not in entry:
        file_system["/"]["permissions"]={
            "read": True,
            "write": True,
            "execute": True
        }
    iterate_entry(entry)

def iterate_entry(entry):
    entry = entry["children"]
    for elemnent in entry :
        if "permissions" not in entry[elemnent]:
            if entry[elemnent]["type"]=="directory":
                entry[elemnent]["permissions"]={
                    "read": True,
                    "write": True,
                    "execute": True
                }
            else:
                entry[elemnent]["permissions"]={
                    "read": True,
                    "write": True,
                    "execute": False
                }
        if entry[elemnent]["type"]=="directory":
            iterate_entry(entry[elemnent])
        
def chmod(file_system, current_directory, arguments, username):

    if len(arguments) > 3 or len(arguments)<2:
        print("[ERROR] This command accepts exactly 3 arguemnts")
        return

    filename= arguments[-1]
    temp_dict = get_directory(file_system,current_directory)

    if filename not in temp_dict["children"]:
        print("[ERROR] entry not found ")
        return

    if not ( username == "admin" or temp_dict["children"][filename]["owner"]== username):
        print("[ ERROR]  you do not have the permissions")
        return
        
    if len(arguments)==3:
        permission = arguments[0]
        value= arguments[1]

        if not (permission=="read" or permission=="write" or permission=="execute") :
            print("[ERROR] permission does not exist")
            return

        if not (value=="false" or value=="true" ):
            print("[ERROR] value does not exist")
            return

        if value == "false":
            value= False
        else :
            value= True

        temp_dict["children"][filename]["permissions"][permission]=value
        

    elif len(arguments)==2:
        permission= arguments[0]
        if len(permission)==0:
            print("[ERROR] permission can not be empty")
            return
        symbol = permission[0]
        if len(symbol)==0:
            print("[ERROR] symbol can not be empty")
            return
        specified_permission = permission[1:]
        if permission.startswith("+") or (
            permission.startswith("-")
            and all(letter in "rwx" for letter in permission[1:])
        ):

            if  len(specified_permission) < 1 or  len(specified_permission) > 3:
                print("[ERROR] number of permissions must be between 1 and 3")
                return
            if symbol not in ("+","-"):
                print("invalid symbol")
                return

            if len(set(permission)) != len(permission):
                print("[ERROR] no duplicates allowed !")
                return
            for letter in specified_permission:
                if letter not in ("r","w","x")  : 
                    print("invalid permission")
                    return

            for letter in specified_permission:
                if letter=="r":
                    final_permission="read"
                elif letter=="w":
                    final_permission="write"
                else:
                    final_permission="execute"
                if symbol=="+":
                    temp_dict["children"][filename]["permissions"][final_permission]=True
                else:
                    temp_dict["children"][filename]["permissions"][final_permission]=False
                    


        elif not permission in ("0", "1", "2", "3", "4", "5", "6", "7") :
            if len(permission) != 3 or permission[0] not in ("r", "-") or permission[1] not in ("w", "-") or permission[2] not in ("x", "-") :
                print("invalid permissions")
                return
            
            if permission[0] =="r":
                read_permission = True
            else:
                read_permission= False

            if permission[1] =="w":
                write_permission = True
            else:
                write_permission= False

            if permission[2] =="x":
                execute_permission = True
            else:
                execute_permission= False

            temp_dict["children"][filename]["permissions"]["read"]=read_permission
            temp_dict["children"][filename]["permissions"]["write"]=write_permission
            temp_dict["children"][filename]["permissions"]["execute"]=execute_permission


        else :
            number = int(permission)
            if number> 7 or number< 0 :
                print("invalid permission option it msut be between 0 and 7 ")
                return
            
            if number >= 4 :
                read_permission=True
            else:
                read_permission=False

            if number % 2 ==0:
                execute_permission=False
            else:
                execute_permission=True

            if number==7 or number==6 or number==3 or number==2:
                write_permission=True
            else:
                write_permission=False

            temp_dict["children"][filename]["permissions"]["read"]=read_permission
            temp_dict["children"][filename]["permissions"]["write"]=write_permission
            temp_dict["children"][filename]["permissions"]["execute"]=execute_permission

                

    print(f"[SUCCESS] {filename} permissions changed !")



def find(file_system, current_directory, arguments, username):

    if not len(arguments) ==1 :
        print("[ERROR] only one argument is accepted")
        return
    matches=[]


    matches=find_recursive(file_system, current_directory, arguments[0], username, matches)


    if len(matches)==0:
        print("No matching entries found.")
        return
    
    for match in matches :
        print(match)
def find_recursive(file_system, current_directory, target_name, username, matches):

    temp_dict = get_directory(file_system, current_directory)
    if has_permission(username, temp_dict, "read") and has_permission(username, temp_dict, "execute") :
        for entry in temp_dict["children"]:
            if entry == target_name:
                matches.append(resolve_path(current_directory,entry))

            if has_permission(username, temp_dict["children"][entry], "read") and has_permission(username, temp_dict["children"][entry], "execute") and temp_dict["children"][entry]["type"] =="directory":
                child_path = resolve_path(current_directory, entry)
                matches=find_recursive(file_system,child_path,target_name,username,matches)
    return matches

def grep(file_system, current_directory, arguments, username):

    if len(arguments) not in (2,3) :
        print("[ERROR] only 2 or 3 arguemtns are accepted")
        return

    word=arguments[-2]
    filename=arguments[-1]
    
    temp_dict = get_directory(file_system,current_directory)


    if not has_permission(username,temp_dict,"execute") or not has_permission(username,temp_dict,"read") :
        print("[ACESS DENIED]")
        return


    if filename not in temp_dict["children"]:
        print("[ERROR] file not found")
        return

    if temp_dict["children"][filename]["type"] == "directory":
        print("[ERROR] target must be a file ")
        return
    
    if  not has_permission(username,temp_dict["children"][filename],"read"):
        print("[ACESS DENIED]")
        return
    
    file_content = temp_dict["children"][filename]["content"]
    if len(arguments)== 2 :
        if word in file_content :
            lines = file_content.splitlines()
            for line in lines :
                if word in line:
                    print(line)
        else :
            print("[INFO] No matches found")

    elif len(arguments)== 3:

        if not arguments[0].startswith("-"):
            print("[ERROR] undefinded argument")
            return

        if arguments[0] not in ("-inc","-in","-ic","-i","-nc","-n","-c","-cni","-nci","-icn","-cin","-nic","-ci","-ni","-cn"):
            print("[ERROR] undefined argument")
            return


        i=0
        comparison_word = word
        if "i" in arguments[0] :
            comparison_word = word.lower()
        lines = file_content.splitlines()
        for position, line in enumerate(lines,start=1) :
            comparison_line=line
            if "i" in arguments[0] :
                comparison_line = line.lower()
            if comparison_word in comparison_line:
                i=i+1
                if "n" in arguments[0] and "c" not in arguments[0]:
                    print(position,line)
                elif "i" in arguments[0] and "n" not in arguments[0] and "c" not in arguments[0]:
                    print(line)
        if "c" in arguments[0] :
            print(i)      
        elif "c"not in arguments[0] and i == 0 :
            print("[INFO] No matches found")





        
def head(file_system, current_directory, arguments, username):

    parts  = prepare_file_preview(file_system, current_directory, arguments, username)

    if not parts    :
        return

    number=parts[0]
    lines=parts[1]

    if number > len(lines):
        for line in lines :
            print(line)
    else :
        for i in range(0,number):
            print(lines[i])
    

def tail(file_system, current_directory, arguments, username):

    parts = prepare_file_preview(file_system, current_directory, arguments, username)

    if not parts :
        return
    
    number=parts[0]
    lines=parts[1]

    if number > len(lines):
        for line in lines :
            print(line)       
    else :
        for i in range(len(lines) - number,len(lines),1):
            print(lines[i])



def prepare_file_preview(file_system, current_directory, arguments, username):



    if len(arguments) not in (1,3):
        print("[ERROR] only 1 or 3 arguemtns are accpeted")
        return None


    filename=arguments[-1]

    if len(arguments) == 1 :
        number = 10 
    elif len(arguments) == 3 :
        try : 
            initial_number = int(arguments[1])
        except ValueError:
            print("[ERROR] second argument must be a number ")
            return None
        if arguments[0] =="-n":
            if  arguments[1].isnumeric() and  initial_number >= 0:
                number = initial_number
            else : 
                print("[ERROR] second argument must be a  positiv number")
                return None
        else:
            print("[ERROR] wrong argument")
            return None

    temp_dict = get_directory(file_system,current_directory)
    
    
    if not has_permission(username,temp_dict,"execute") or not has_permission(username,temp_dict,"read") :
        print("[ACESS DENIED]")
        return None
    
    
    if filename not in temp_dict["children"]:
        print("[ERROR] file not found")
        return None
    
    if temp_dict["children"][filename]["type"] == "directory":
        print("[ERROR] target must be a file ")
        return
        
    if  not has_permission(username,temp_dict["children"][filename],"read"):
        print("[ACESS DENIED]")
        return None


    file_content = temp_dict["children"][filename]["content"]
    lines = file_content.splitlines()

    if file_content =="" or number==0:
        print("[INFO] file emtpy or  0 argument")
        return None

    parts=[number,lines]


    return parts


def append(file_system, current_directory, arguments, username):

    if  len(arguments)< 2:
        print("[ERROR] at elast 2 arguments are accepted")
        return

    filename = arguments[0]

    temp_dict = get_directory(file_system,current_directory)
    
    
    if not has_permission(username,temp_dict,"execute") or not has_permission(username,temp_dict,"read") :
        print("[ACESS DENIED]")
        return None
    
    
    if filename not in temp_dict["children"]:
        print("[ERROR] file not found")
        return None
    
    if temp_dict["children"][filename]["type"] == "directory":
        print("[ERROR] target must be a file ")
        return

    if  not has_permission(username,temp_dict["children"][filename],"write"):
        print("[ACESS DENIED]")
        return None

    
    parts =arguments[1:]
    content=" ".join(parts)
    existing_content = temp_dict["children"][filename]["content"]
    if existing_content =="":
        temp_dict["children"][filename]["content"]= content
    elif not existing_content.endswith("\n"):
        temp_dict["children"][filename]["content"]= temp_dict["children"][filename]["content"] +"\n" + content
    elif existing_content.endswith("\n"):
        temp_dict["children"][filename]["content"]= temp_dict["children"][filename]["content"]  + content

    
    print(f"file '{filename}' updated.")
    
    
def wc(file_system, current_directory, arguments, username):

    if len(arguments) not in (1,2):
        print("[ERROR] only one or twoo arguments are accepted")
        return

    if len(arguments) == 1:
        filename = arguments[0]
    else:
        filename = arguments[1]
    

    temp_dict = get_directory(file_system,current_directory)
    
    
    if not has_permission(username,temp_dict,"execute") or not has_permission(username,temp_dict,"read") :
        print("[ACESS DENIED]")
        return None
    
    
    if filename not in temp_dict["children"]:
        print("[ERROR] file not found")
        return None
    
    if temp_dict["children"][filename]["type"] == "directory":
        print("[ERROR] target must be a file ")
        return

    if  not has_permission(username,temp_dict["children"][filename],"read"):
        print("[ACESS DENIED]")
        return None
    
    lines = temp_dict["children"][filename]["content"].splitlines()


    if temp_dict["children"][filename]["content"] =="":
        number_of_characters=0
    else:
        number_of_characters=len(temp_dict["children"][filename]["content"])

    if temp_dict["children"][filename]["content"] =="":
        number_of_lines=0
    else:
        number_of_lines=len(lines)


    if temp_dict["children"][filename]["content"] =="":
        total_words=0
    else:
        total_words=0
        for line in lines :
            total_words=total_words+len(line.split())
        
            

    if len(arguments)==1:
        print("Characters:",number_of_characters)
        print("Lines:",number_of_lines)
        print("words:",total_words)
    else:
        
        if not arguments[0].startswith("-"):
            print("[ERROR] undefinded argument")
            return

        if arguments[0] not in ("-lwc","-lw","-lc","-l","-wc","-w","-c","-cwl","-wcl","-lcw","-clw","-wlc","-cl","-wl","-cw"):
            print("[ERROR] undefined argument")
            return
        if "c" in arguments[0]:
            print("Characters:",number_of_characters)

        if "l" in arguments[0]:
            print("Lines:",number_of_lines)


        if "w" in arguments[0]:
            print("words:",total_words)


def is_valid_name(name):

    final_name=name.strip()
    if final_name =="":
        return False
    if final_name in (".",".."):
        return False
    if "/" in final_name or "\\" in final_name :
        return False
    return True

def validate_file_system(file_system):
    if not isinstance(file_system, dict):
        return False

    if "/" not in file_system:
        return False

    root = file_system["/"]

    if not isinstance(root, dict):
        return False

    if root.get("type") != "directory":
        return False

    if not isinstance(root.get("children"), dict):
        return False

    return True

def hash_password(password):
    salt = secrets.token_hex(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        bytes.fromhex(salt),
        600000
    ).hex()

    return f"{salt}:{password_hash}"

def verify_password(password, stored_password):
    try:
        salt, stored_hash = stored_password.split(":")

        password_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode(),
            bytes.fromhex(salt),
            600000
        ).hex()

        return hmac.compare_digest(password_hash, stored_hash)

    except (ValueError, TypeError, AttributeError):
        return False

def is_password_hashed(password):
    if not isinstance(password, str):
        return False

    parts = password.split(":")

    if len(parts) != 2:
        return False

    salt, password_hash = parts

    if len(salt) != 32 or len(password_hash) != 64:
        return False

    try:
        bytes.fromhex(salt)
        bytes.fromhex(password_hash)
        return True

    except ValueError:
        return False

def validate_users(users):
    if not isinstance(users, dict):
        return False

    if "admin" not in users:
        return False

    for username, data in users.items():

        if not is_valid_name(username):
            return False

        if not isinstance(data, dict):
            return False

        if not isinstance(data.get("password"), str):
            return False

        if not data["password"]:
            return False

        if data.get("role") not in ("admin", "guest"):
            return False

    if users["admin"]["role"] != "admin":
        return False

    return True

def can_access_path(file_system, path, username):
    if username == "admin":
        return True

    current = file_system["/"]
    current_path = ""

    parts = path.strip("/").split("/")

    for part in parts:
        if not part:
            continue

        if part not in current.get("children", {}):
            return False

        current = current["children"][part]
        current_path += "/" + part

        if current.get("type") != "directory":
            return False

        if current_path == "/home":
            continue

        if not has_permission(username, current, "execute"):
            return False

    return True

if __name__ == "__main__":

    file_system = load_file_system()
    migrate_permissions(file_system)
    boot_system()
    users=load_users()
    username=login(users)
    if not username:
        print("[ERROR] Too many failed attempts.")
        print("Access denied.")
    else :
        welcome_screen()
        terminal(file_system,username,users)