import json
import os

DB_PATH = "./data"

class Table:
    def __init__(self, name, schema):
        self.name = name
        self.schema = schema  # e.g., {"id": "int", "name": "str"}
        self.rows = []
        self.pk_index = {}    # Basic Indexing: Map ID -> Row Data
        self.file_path = os.path.join(DB_PATH, f"{name}.json")
        self.load()

    def load(self):
        """Loads data from disk into memory."""
        if os.path.exists(self.file_path):
            with open(self.file_path, 'r') as f:
                data = json.load(f)
                self.rows = data.get("rows", [])
                # Rebuild Index
                pk_col = list(self.schema.keys())[0] # Assume 1st col is PK
                self.pk_index = {row[pk_col]: row for row in self.rows}

    def save(self):
        """Persists data to disk."""
        if not os.path.exists(DB_PATH):
            os.makedirs(DB_PATH)
        with open(self.file_path, 'w') as f:
            json.dump({"schema": self.schema, "rows": self.rows}, f, indent=2)

    def validate(self, row_data):
        """Ensures data types match schema."""
        if len(row_data) != len(self.schema):
            raise ValueError(f"Column count mismatch. Expected {len(self.schema)}")
        
        # Simple Type Checking
        for (col, expected_type), value in zip(self.schema.items(), row_data.values()):
            if expected_type == "int" and not isinstance(value, int):
                raise TypeError(f"Column '{col}' expected int, got {type(value)}")
            # Add more types (str, float) here as needed

    def insert(self, row_data):
        """CRUD: Create"""
        pk_col = list(self.schema.keys())[0]
        pk_val = row_data[pk_col]

        if pk_val in self.pk_index:
            raise ValueError(f"Duplicate Primary Key: {pk_val}")

        self.validate(row_data)
        self.rows.append(row_data)
        self.pk_index[pk_val] = row_data
        self.save()
        return f"Inserted 1 row into {self.name}"

    def select(self, where_col=None, where_val=None):
        """CRUD: Read (Linear Scan or Index Lookup)"""
        # OPTIMIZATION: If searching by PK, use Index!
        pk_col = list(self.schema.keys())[0]
        if where_col == pk_col and where_val in self.pk_index:
            return [self.pk_index[where_val]]

        # Fallback: Linear Scan (O(N))
        results = []
        for row in self.rows:
            if not where_col or str(row.get(where_col)) == str(where_val):
                results.append(row)
        return results
    
    def delete(self, where_col, where_val):
        """CRUD: Delete"""
        initial_count = len(self.rows)
        self.rows = [r for r in self.rows if str(r.get(where_col)) != str(where_val)]
        
        if len(self.rows) != initial_count:
            self.save()
            # Rebuild index for safety
            self.load() 
            return "Row(s) deleted."
        return "No rows match criteria."

class Database:
    def __init__(self):
        self.tables = {}
        self.load_existing_tables()

    def load_existing_tables(self):
        if not os.path.exists(DB_PATH): return
        for filename in os.listdir(DB_PATH):
            if filename.endswith(".json"):
                table_name = filename.replace(".json", "")
                # Load schema from file to initialize
                with open(os.path.join(DB_PATH, filename), 'r') as f:
                    data = json.load(f)
                    self.tables[table_name] = Table(table_name, data["schema"])

    def create_table(self, name, schema):
        if name in self.tables:
            raise ValueError("Table already exists.")
        self.tables[name] = Table(name, schema)
        self.tables[name].save()
        return f"Table '{name}' created."
    
    def get_table(self, name):
        if name not in self.tables:
            raise ValueError(f"Table '{name}' not found.")
        return self.tables[name]