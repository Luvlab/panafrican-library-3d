import re

with open('src/main.js', 'r') as f:
    content = f.read()

# We want to extract 'function create...() { ... }'
# and write them to src/items.js, then export them, and import in main.js
# This is tricky with regex, so let's do it semi-manually or using a simple block finder.

def extract_functions(names):
    global content
    extracted = []
    
    for name in names:
        pattern = r"(function\s+" + name + r"\s*\([^)]*\)\s*\{)"
        match = re.search(pattern, content)
        if not match:
            print(f"Could not find {name}")
            continue
            
        start_idx = match.start()
        
        # Find the matching closing brace
        brace_count = 0
        end_idx = start_idx
        in_string = False
        string_char = ''
        
        started = False
        for i in range(start_idx, len(content)):
            char = content[i]
            
            if not in_string:
                if char in ("'", '"', '`'):
                    in_string = True
                    string_char = char
                elif char == '{':
                    brace_count += 1
                    started = True
                elif char == '}':
                    brace_count -= 1
            else:
                if char == string_char and content[i-1] != '\\':
                    in_string = False
                    
            if started and brace_count == 0:
                end_idx = i + 1
                break
                
        func_body = content[start_idx:end_idx]
        extracted.append(func_body)
        
        # remove from content
        content = content[:start_idx] + content[end_idx:]
        
    return extracted

items_to_extract = [
    "createDesk", "createChair", "createLamp", "createLaptop", 
    "createBookshelf", "createWoodenBookshelf", "createPottedPlant", 
    "createRedBookDisplay", "createPosterWall", "createMonitor",
    "createVinylPlayer", "createSpeaker", "createFloorCushion",
    "createRug", "createTable", "createSofa"
]

extracted_funcs = extract_functions(items_to_extract)

if extracted_funcs:
    with open('src/items.js', 'w') as f:
        f.write('import * as THREE from "three";\n\n')
        for func in extracted_funcs:
            f.write("export " + func + "\n\n")
            
    with open('src/main.js', 'w') as f:
        # Add imports at the top
        imports = "import {\n  " + ",\n  ".join([n for n in items_to_extract if "export function " + n in "".join(extracted_funcs) or n in "".join(extracted_funcs)]) + "\n} from './items.js';\n"
        f.write(imports + content)
        
    print("Extraction complete!")
else:
    print("No functions extracted.")

