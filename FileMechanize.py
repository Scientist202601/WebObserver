import json

def save_data_to_file(file_path:str, data:list, operacion:str): 
    try: 
        with open(file_path, operacion, encoding="utf-8") as file: 
            json.dump(list(data), file, indent=2, ensure_ascii=False) 
    except FileExistsError: 
        print("The file is exist")
    except OSError as ose: 
        if ose.errno == 28: print("The space is full on this divice")
        else: raise 

def get_data_from_file(file_path:str): 
    try: 
        with open(file_path, "r", encoding="utf-8") as file: 
            return list(json.load(file))
    except FileNotFoundError: 
        raise f"File not foud {file_path} make shure the paths is correct"