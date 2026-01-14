# PesaDB (Junior Dev Challenge '26)

PesaDB is a lightweight, file-based Relational Database Management System (RDBMS) written in Python. It supports basic SQL commands, persistent storage using JSON, and includes a trivial web application to demonstrate usage.

## Features
* **Architecture:** Modular design separating the Parser, Execution Engine, and Storage.
* **SQL Support:** CREATE, INSERT, SELECT, DELETE.
* **Indexing:** In-memory Hash Map for O(1) Primary Key lookups.
* **Persistence:** Data is saved to disk in JSON format.

## How to Run

1.  **Install Dependencies:**
    ```bash
    pip install flask
    ```

2.  **Run the REPL (Interactive Mode):**
    ```bash
    python main.py
    ```

3.  **Run the Web Application:**
    ```bash
    python app.py
    ```
    Then open http://127.0.0.1:5000 in your browser.

## Trade-offs & Design Decisions
* **Why JSON?** I chose JSON for storage because it is human-readable and easy to debug within the short timeframe. For a production system, I would use a binary format or B-Trees for performance.
* **Indexing:** Currently, indices are loaded entirely into RAM. This is fast but limits the dataset size to available memory.