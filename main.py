from core.parser import SQLParser
import sys

def main():
    print("Welcome to PesaDB v1.0")
    print("Type 'exit' to quit.")
    
    parser = SQLParser()

    while True:
        try:
            query = input("PesaDB > ")
            if query.lower() in ["exit", "quit"]:
                break
            
            result = parser.parse(query)
            
            # Pretty Print Results
            if isinstance(result, list):
                if len(result) == 0:
                    print("No results found.")
                else:
                    print(f"Found {len(result)} rows:")
                    for row in result:
                        print(row)
            else:
                print(result)

        except KeyboardInterrupt:
            print("\nExiting...")
            break

if __name__ == "__main__":
    main()