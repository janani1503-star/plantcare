# Plant Care Tracker

## Description

This is a simple command-line application designed to help users track the care of their plants. It utilizes Object-Oriented Programming (OOP) principles to manage different types of plants and care reminders. This version does not require user login; all data is managed for a single, implicit user.

## How to Run the Application

1.  **Clone the repository (or download the project files):**

    ```bash
    git clone https://github.com/Khairallaa/plant-care-tracker
    cd oop_project
    ```

2.  **Navigate to the project directory:**

    ```bash
    cd oop_project
    ```

3.  **Run the main application:**

    ```bash
    python3 main.py
    ```

    The application will start, and you will be presented with a menu to add plants, track care, and view reminders.

## Project Structure

```
./oop_project/
├── main.py
├── src/
│   ├── __init__.py
│   ├── plant.py
│   └── tracker.py
├── data/
│   └── app_data.json (created after first save)
└── README.md
└── todo.md
```

## Classes and Their Responsibilities

### `Plant` Class
-   **Attributes**: `name`, `plant_type`, `care_instructions`
-   **Methods**: `water()`, `fertilize()`
-   **Responsibilities**: Represents a generic plant with basic care actions.

### `Flower` Class (inherits from `Plant`)
-   **Attributes**: `color` (in addition to `Plant` attributes)
-   **Methods**: `bloom()`
-   **Responsibilities**: Represents a specific type of plant (flower) with a unique action.

### `Tree` Class (inherits from `Plant`)
-   **Attributes**: `height` (in addition to `Plant` attributes)
-   **Methods**: `grow()`
-   **Responsibilities**: Represents a specific type of plant (tree) with a unique action.

### `Tracker` Class
-   **Attributes**: `reminders` (dictionary to store care reminders)
-   **Methods**: `track_plant_care()`, `display_reminders()`
-   **Responsibilities**: Tracks and displays care reminders for plants.

## Data Persistence

The application uses a `data/app_data.json` file to save and load plant data and care reminders. This ensures that your data is preserved between sessions.

## Future Improvements

-   **GUI**: Implement a graphical user interface using libraries like Tkinter or PyQt for a more user-friendly experience.
-   **Advanced Reminders**: Implement scheduled reminders with notifications.
-   **More Plant Types**: Add more specialized plant classes with unique attributes and methods.
-   **Search and Filter**: Allow users to search and filter their plants or reminders.
-   **Error Handling**: More robust error handling for user inputs and file operations.


