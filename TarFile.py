import sys
import tarfile
import io

def analyze_tar_archive(binary_data):
    with tarfile.open(fileobj=io.BytesIO(binary_data), mode='r:*') as tar:
        files = [file for file in tar.getmembers() if file.isfile()]
        num_files = len(files)
        total_size = sum(file.size for file in files)
        return num_files, total_size

hex_dump_bytes = sys.stdin.buffer.read()
binary_data = bytes.fromhex(hex_dump_bytes.decode('utf-8').replace('\n', '').replace(' ', ''))
num_files, total_size = analyze_tar_archive(binary_data)
print(total_size, num_files)
