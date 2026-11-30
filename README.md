# PyOS v1.0

A Python-based operating system simulator featuring a Linux-inspired command-line interface, virtual filesystem, user authentication, permission management and persistent data storage.

## Overview

PyOS is an educational project developed from scratch in Python to explore fundamental operating system concepts through a simulated terminal environment.

## Features

- Simulated system boot sequence and interactive terminal
- Hierarchical virtual filesystem and path resolution
- File and directory management
- Multi-user authentication and salted PBKDF2-SHA256 password hashing
- Owner-based access control and file permissions
- File searching, text processing and command history
- Persistent JSON storage and automatic plaintext password migration
- Error handling and input validation

## Technologies

Python 3, JSON, PBKDF2-SHA256 and the Python standard library. No external dependencies are required.

## Getting Started

Clone or download the repository, open a terminal inside the project directory and run:

```bash
python main.py
```

## Default Accounts

| Username | Password | Role |
| --- | --- | --- |
| admin | admin123 | Administrator |
| guest | guest123 | Standard user |

These credentials are for demonstration purposes. Change passwords using `passwd`.

## Available Commands

### System Commands

| Command | Description |
| --- | --- |
| `help` | Display available commands |
| `echo` | Print a message |
| `clear` | Clear the terminal |
| `shutdown` | Shut down PyOS |
| `history` | Display command history |
| `whoami` | Display current username |

### Filesystem Commands

| Command | Description |
| --- | --- |
| `pwd` | Display current directory |
| `ls` | List directory contents |
| `tree` | Display filesystem hierarchy |
| `cd` | Change directory |
| `mkdir` | Create a directory |
| `rmdir` | Remove an empty directory |
| `touch` | Create a file |
| `write` | Write content to a file |
| `cat` | Display file content |
| `rm` | Delete a file |
| `cp` | Copy a file |
| `mv` | Move a file |
| `append` | Append content to a file |
| `stat` | Display entry information |

### User and Permission Commands

| Command | Description |
| --- | --- |
| `adduser` | Create a user |
| `deluser` | Delete a user |
| `users` | List user accounts |
| `passwd` | Change password |
| `su` | Switch user |
| `chmod` | Modify permissions |
| `chown` | Change ownership |

### Search and Text Processing

| Command | Description |
| --- | --- |
| `find` | Search for filesystem entries |
| `grep` | Search within a file |
| `head` | Display the first lines of a file |
| `tail` | Display the last lines of a file |
| `wc` | Count lines, words and characters |

## Example Session

```text
admin@pyos> mkdir documents
admin@pyos> cd documents
admin@pyos> touch notes.txt
admin@pyos> write notes.txt Hello World
admin@pyos> append notes.txt Welcome to PyOS
admin@pyos> cat notes.txt
Hello World
Welcome to PyOS
admin@pyos> pwd
/home/admin/documents
admin@pyos> shutdown
```

## Project Structure

```text
PyOS/
├── main.py
├── README.md
├── .gitignore
├── filesystem.json  (generated locally)
└── users.json       (generated locally)
```

## Learning Objectives

- Operating system fundamentals
- Hierarchical data structures and recursive algorithms
- Command parsing
- Authentication and authorization
- Password hashing
- Data serialization and persistent storage
- Exception handling

## Limitations

PyOS is an educational simulator, not a real operating system. It does not implement hardware management, process scheduling, physical memory management or production-grade security isolation. Local JSON files should not be treated as secure storage or committed to the repository.

## Author

Amine — Computer Science Student, Technische Universität Braunschweig, Germany.

## Version

PyOS v1.0 — Initial Release
