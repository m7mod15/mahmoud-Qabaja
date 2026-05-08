


def encode_image(input_bmp, message, output_bmp):
   
    binary_message = ''.join(format(ord(char), '08b') for char in message)
    binary_message += '00000000' 

    
    with open(input_bmp, 'rb') as f:
        data = bytearray(f.read())

    header = data[:54] 
    pixels = data[54:]

    
    new_pixels = bytearray()
    bit_index = 0
    
    for byte in pixels:
        if bit_index < len(binary_message):
           
            new_byte = (byte & 0xFE) | int(binary_message[bit_index])
            new_pixels.append(new_byte)
            bit_index += 1
        else:
            new_pixels.append(byte)

    
    with open(output_bmp, 'wb') as f:
        f.write(header + new_pixels)
    
    print("---------------------------------------")
    print(" Done Secret message hidden successfully.")
    print(f"New file created: {output_bmp}")
    print("---------------------------------------")


input_file = 'original.bmp'        
secret_text = 'LAMA Darawesh_CYBER and mahmoud_Qabaja_Cyber'   
output_file='secret_image.bmp'

try:
    encode_image(input_file, secret_text, output_file)
except FileNotFoundError:
    print(" خطأ: لم أجد ملف original.bmp في المجلد")