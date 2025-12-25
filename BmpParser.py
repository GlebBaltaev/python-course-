import struct
import sys

DIB_HEADER_SIZES = {12, 40, 52, 56, 64, 108, 124, 136}

def read_bmp_header(data):
    
    if len(data) < 14:
        return "Not a Windows BMP"
    if data[:2] != b'BM':
        return "Not a Windows BMP"
    if len(data) < 14 + 4:
        return "Incorrect header size"
    
    file_size = struct.unpack('<I', data[2:6])[0]
    real_file_size = len(data)

    if file_size != real_file_size:
        return "Incorrect size"
    
    dib_header_size = struct.unpack('<I', data[14:18])[0]

    if dib_header_size not in DIB_HEADER_SIZES:
        return "Incorrect header size"

    if len(data) < 14 + dib_header_size:
        return "Incorrect header size"
    if dib_header_size == 12:
        width, height, color_planes, bits_per_pixel = struct.unpack('<HHHH', data[18:26])
        compression_method, image_size = 0, 0  
    else:
        width, height, color_planes, bits_per_pixel, compression_method, image_size = struct.unpack('<IiHHII', data[18:38])

    row_size = (width * bits_per_pixel + 31) // 32 * 4 
    image_size_calculated = row_size * abs(height)

    if image_size != image_size_calculated and image_size != image_size_calculated + 2:
        return "Incorrect image size"
    
    padding_size = 2 if image_size == image_size_calculated + 2 else 0
    return f"{width} {abs(height)} {bits_per_pixel} {compression_method} {padding_size}"


data = sys.stdin.buffer.read()
result = read_bmp_header(data)
print(result)