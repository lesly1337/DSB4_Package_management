#!/usr/bin/env python3
import os

'''
python3 -c "import os;
print(os.environ.get('VIRTUAL_ENV'))"
'''

if __name__ == '__main__':
    print("Your current virtual env is " + os.environ.get('VIRTUAL_ENV'))