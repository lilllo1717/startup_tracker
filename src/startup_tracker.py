import json
from pathlib import Path

def main():
    path = Path("data/raw/dealroom.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    print("Startup tracker running")


    print(data[0])

if __name__ == "__main__":
    main()