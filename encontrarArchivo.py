import os
from concurrent.futures import ThreadPoolExecutor

def search_file(file_name, initial_path):
    def search_in_directory(path):
        
        print('Buscando ...')
        
        for current_path, _, files in os.walk(path):
            if file_name in files:
                return os.path.join(current_path, file_name)
        return None
    with ThreadPoolExecutor() as executor:
        results = list(executor.map(search_in_directory, [initial_path]))
        
    results = [result for result in results if result is not None] 
    
    return results[0] if results else None   


file_name_to_search = 'libro.txt'
initial_path_to_search = 'C:/Users/user/Desktop'
found_path = search_file(file_name_to_search, initial_path_to_search)

if found_path:
    print(f'El archiv {file_name_to_search} se ha encontrado en la ruta {found_path}')
else:
    print(f'El archivo {file_name_to_search} no se encontró en el sistema')