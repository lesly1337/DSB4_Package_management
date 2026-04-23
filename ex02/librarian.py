#!/usr/bin/env python3
import os
import subprocess

if __name__ == '__main__':
    if ( os.path.basename(os.environ.get('VIRTUAL_ENV')) == "hannahco" ):
        result = subprocess.run(['pip', 'install', 'beautifulsoup4'], capture_output=True, text=True, check=True )
        result = subprocess.run(['pip', 'install', 'pytest'], capture_output=True, text=True, check=True)
        result = subprocess.run(['pip', 'freeze'], capture_output=True, text=True, check=True)
        print(result.stdout)
        with open("requirements.txt", 'w') as fw:
            fw.write(result.stdout)
        result = subprocess.run(['pip', 'install', 'venv-pack'], capture_output=True, text=True, check=True)
        result = subprocess.run(['venv-pack', '-o', 'hannahco.tar.gz'], capture_output=True, text=True, check=True)
        
    else:
        raise ValueError("Wrong environment in")