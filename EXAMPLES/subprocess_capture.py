import sys
from subprocess import run, Popen, CalledProcessError, PIPE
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
print(f"{full_cmd = }")


# capture stdout
try:
    process  = run(full_cmd, stdout=PIPE) # returns process object
    print('-' * 60)
    print("Output (stdout):", process.stdout.decode()) # stdout is returned as bytes (decode to str)
    print('-' * 60)
    print(f"{process.returncode = }")
except CalledProcessError as e:
    print("Process failed with return code", e.returncode)

print('-' * 50)

