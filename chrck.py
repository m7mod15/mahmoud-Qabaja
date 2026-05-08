
def extract_hidden_data(file_path):
    with open(file_path, 'rb') as f:
        img_data = f.read()
    
    pixel_bytes = img_data[54:]
    binary_stream = ""
    
    for b in pixel_bytes[:2000]:
        binary_stream += str(b & 1)

    segments = [binary_stream[i:i+8] for i in range(0, len(binary_stream), 8)]
    
    result = ""
    for s in segments:
        character = chr(int(s, 2))
        if character == '\x00':
            break
        result += character
    return result

image_to_check = 'secret_image.bmp'
try:
    final_message = extract_hidden_data(image_to_check)
    print("----------------------------------------")
    print(final_message)
    print("----------------------------------------")
except:
    print("Error accessing the file.")