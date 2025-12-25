def calculator():
    variables = {} 

    while True:
        line = input().strip()  

        if line == "": 
            break
        if line.startswith("#"): 
            continue

        if "=" in line:
            parts = line.split("=", 1)
            left, right = parts[0].strip(), parts[1].strip()
            if not left.isidentifier():
                print("Assignment error")
                continue
            try:
                value = eval(right, {}, variables) 
                variables[left] = value 
            except NameError:
                print("Name error")
            except SyntaxError:
                print("Syntax error")
            except Exception:
                print("Runtime error")
        else:
            try:
                tokens = line.replace('(', ' ').replace(')', ' ').split()
                for token in tokens:
                    if token.isidentifier() and token not in variables:
                        print("Name error")
                        break
                else:
                    result = eval(line, {}, variables)  
                    print(result)
            except NameError:
                print("Name error")
            except SyntaxError:
                print("Syntax error")
            except Exception:
                print("Runtime error")

calculator()
