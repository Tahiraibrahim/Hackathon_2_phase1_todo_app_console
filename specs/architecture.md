# Architecture Documentation

## Phase 1: Console Application

### Overview

Phase 1 implements a basic command-line todo application with essential CRUD operations. The architecture is kept simple and focused on core functionality using pure Python.

### Tech Stack

- **Language**: Pure Python (Standard Library only)
- **Version**: Python 3.13+
- **Storage**: In-Memory (No database)
- **Interface**: Text-based console menu

### System Components

#### Core Modules

- **Task Manager**: Handles task creation, reading, updating, and deletion
- **Storage Layer**: In-memory list of dictionaries (no persistence)
- **CLI Interface**: Simple text-based menu for user interaction

### Design Decisions

1. **Simplicity First**: Phase 1 prioritizes straightforward implementation over advanced features
2. **In-Memory Storage**: Tasks are stored in memory only (no persistence between sessions)
3. **User Interface**: Menu-driven console interface with numbered options
4. **Pure Python**: Uses only Python standard library, no external dependencies

### Data Model

#### Data Structure

Tasks are stored as a **List of Dictionaries**:

```python
[
    {
        "id": 1,
        "title": "Complete project documentation",
        "description": "Write specs for all features",
        "done": False
    },
    {
        "id": 2,
        "title": "Review code",
        "description": "",
        "done": True
    }
]
```

#### Task Entity

- `id`: Integer - Unique identifier for each task
- `title`: String - Task title (required)
- `description`: String - Task description (optional)
- `done`: Boolean - Completion status (False = incomplete, True = complete)

### Future Phases

Architecture will evolve in subsequent phases to support:
- File-based or database persistence
- Web interfaces
- Advanced task features (priorities, due dates, categories)
- Multi-user support
- Cloud synchronization
