from core.db import Database

class SQLParser:
    def __init__(self):
        self.db = Database()

    def parse(self, query):
        query = query.strip()
        if not query: return ""
        
        parts = query.split(" ")
        command = parts[0].upper()

        try:
            # CMD: CREATE TABLE users (id:int, name:str)
            if command == "CREATE":
                if parts[1].upper() == "TABLE":
                    table_name = parts[2]
                    # Dirty schema parsing: (id:int,name:str) -> dict
                    schema_str = query.split("(")[1].strip(")")
                    schema = {}
                    for item in schema_str.split(","):
                        col, type_ = item.split(":")
                        schema[col.strip()] = type_.strip()
                    return self.db.create_table(table_name, schema)

            # CMD: INSERT INTO users VALUES (1, "john")
            elif command == "INSERT":
                table_name = parts[2]
                table = self.db.get_table(table_name)
                # Parse values: (1, "john")
                val_str = query.split("(")[1].strip(")")
                values = [v.strip().strip('"') for v in val_str.split(",")]
                
                # Convert to schema types
                row_data = {}
                keys = list(table.schema.keys())
                for i, key in enumerate(keys):
                    val = values[i]
                    if table.schema[key] == "int":
                        val = int(val)
                    row_data[key] = val
                
                return table.insert(row_data)

            # CMD: SELECT * FROM users WHERE id = 1
            elif command == "SELECT":
                # Very basic parser: assumes "SELECT * FROM table" structure
                from_index = parts.index("FROM")
                table_name = parts[from_index + 1]
                table = self.db.get_table(table_name)

                if "WHERE" in parts:
                    where_idx = parts.index("WHERE")
                    col = parts[where_idx + 1]
                    # Skip the "=" sign if it exists as a separate part
                    val_idx = where_idx + 3 if parts[where_idx+2] == "=" else where_idx + 2
                    val = parts[val_idx].strip('"')
                    return table.select(col, val)
                else:
                    return table.select()

            # CMD: DELETE FROM users WHERE id = 1
            elif command == "DELETE":
                table_name = parts[2]
                table = self.db.get_table(table_name)
                if "WHERE" in parts:
                    where_idx = parts.index("WHERE")
                    col = parts[where_idx + 1]
                    val = parts[where_idx + 3].strip('"') # skip "="
                    return table.delete(col, val)

            else:
                return f"Syntax Error: Unknown command {command}"

        except Exception as e:
            return f"Error: {str(e)}"