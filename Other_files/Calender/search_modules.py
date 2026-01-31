import os
import re

imports = set()
for root, dirs, files in os.walk('.'):
    for file in files:
        if file.endswith('.py'):
            with open(os.path.join(root, file), 'r', encoding='utf-8', errors='ignore') as f:
                for line in f:
                    match = re.match(r'^(?:from|import)\s+([a-zA-Z0-9_]+)', line)
                    if match:
                        imports.add(match.group(1))

# Filter out standard library
stdlib = {'os', 'sys', 're', 'json', 'datetime', 'time', 'math', 'random', 'collections'}
external = sorted(imports - stdlib)

print('\n'.join(external))