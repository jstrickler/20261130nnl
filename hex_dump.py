"""
    Dump a file in hex mode
"""
import sys

def hex_dump(file_path, output_width=16):
    offset = 0
    with open(file_path, "rb") as file_in:
        while True:
            buffer = file_in.read(output_width)
            if len(buffer) == 0:
                break
            output_line = ' '.join(f"{b:02x}" for b in buffer)
            print(f"{offset:04d} {output_line}")
            offset += output_width

if __name__ == "__main__":
    for file_path in sys.argv[1:]:
        print(file_path)
        hex_dump(file_path, 8)
        print('-' * 60)
            
