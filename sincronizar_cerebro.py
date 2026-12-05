"""Hook: importa referencias breves, nunca transcripciones."""
import json
from memoria import sync
if __name__ == '__main__':
    sync()
    print(json.dumps({}))
