import sys
from subprocess import run, CalledProcessError
from glob import glob
import shlex

if sys.platform == 'win32':
    CMD = 'cmd /c dir'
    FILES = r'..\DATA\t*'
else:
    CMD = 'ls -ld'
    FILES = '../DATA/t*'

cmd_words = shlex.split(CMD)
cmd_files = glob(FILES)

full_cmd = cmd_words + cmd_files
print(f"Command: {full_cmd}")

try:
    print('-' * 60)
    process = run(full_cmd)
    print('-' * 60)
    print(f"{process.returncode = }")
    
except CalledProcessError as err:
    print("Command failed with return code", err.returncode)
