import os
import zlib
import base64

def coding():
    with open('output_data.txt', 'rb') as f:
        original = f.read()

    compressed = zlib.compress(original)
    encoded = base64.b85encode(compressed).decode('ascii')


    compressed_data = base64.b85decode(encoded)
    original_data = zlib.decompress(compressed_data)

    if original_data == original:
        with open('coding_data.txt', 'wb') as f:
            f.write(encoded.encode('ascii'))
        os.remove('output_data.txt')
        print("数据无误")
        return encoded
    else:
        print("数据错误")
        return None
