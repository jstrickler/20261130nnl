import sys
from subprocess import run, Popen, CalledProcessError, PIPE
from glob import glob
import shlex

if sys.platform == 'win32':
    CMD = 'cmd /c dir'
    FILE = [r'..\DATA\wombat']
else:
    CMD = 'ls -ld'
    FILE = ['../DATA/wombat']

cmd_words = shlex.split(CMD)

full_cmd = cmd_words + FILE
print(f"Command: {full_cmd}")

# capture stderr
try:
    process  = run(full_cmd, stderr=PIPE) # returns process object
    print('-' * 60)
    print("Output (stderr):", process.stderr.decode()) # stderr is returned as bytes (decode to str)
    print('-' * 60)
    print(f"{process.returncode = }")

except CalledProcessError as e:
    print("Process failed with return code", e.returncode)

