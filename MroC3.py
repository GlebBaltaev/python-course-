def extract_bracket_contents(line):
    contents = []
    start = 0
    while True:
        start = line.find('(', start)
        if start == -1:
            break
        end = line.find(')', start)
        if end == -1:
            break
        contents.append(line[start + 1:end])
        start = end + 1
    return contents

def extract_class_name(line):
    class_name_start = line.find("class ") + len("class ")
    class_name_end = line.find("(", class_name_start)
    if class_name_end == -1:
        class_name_end = line.find(":", class_name_start)
    if class_name_start == -1 or class_name_end == -1:
        return None
    
    quot1 = line.find('"')
    quot2 = line.find("'")

    if (quot1 != -1 and quot1 < class_name_start) or (quot2 != -1 and quot2 < class_name_start): return None

    return line[class_name_start:class_name_end].strip()

def linerizator(key, class_dict, mro_cache):
    if key in mro_cache:  
        return mro_cache[key]

    parents = class_dict.get(key, [])
    mro = [key]
    parent_mros = [linerizator(parent, class_dict, mro_cache) for parent in parents]
    parent_mros.append(parents)

    while True:
        non_empty = [seq for seq in parent_mros if seq]
        if not non_empty:
            break
        candidate = None
        for seq in non_empty:
            candidate = seq[0]
            if all(candidate not in s[1:] for s in non_empty):
                break
            candidate = None

        if not candidate:
            return None
        mro.append(candidate)
        for seq in parent_mros:
            if seq and seq[0] == candidate:
                seq.pop(0)

    mro_cache[key] = mro  
    return mro

def is_valid_mro(class_dict):
    mro_cache = {}
    for key in class_dict:
        mro = linerizator(key, class_dict, mro_cache)
        if mro is None:
            return False
    return True


lines = []
while True:
    line = input()
    if line == "":
        break
    lines.append(line)

class_dict = {}
for line in lines:
    class_name = extract_class_name(line)
    if class_name:
        contents = extract_bracket_contents(line)
        if contents:
            class_dict[class_name] = [item.strip() for item in contents[0].split(',')]
        else:
            class_dict[class_name] = []

if is_valid_mro(class_dict):
    print("Yes")
else:
    print("No")
