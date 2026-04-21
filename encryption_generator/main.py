text = "hello world"

# encryption method 
# first convert the character into number 
# create a key like 10
# add each number that is convert from character to key, example 60 is a character converted to number and the key is 10 so 60 + 10 
# convert the number into text (I think this is called ciphertext )

# decryption method
# convert the text into number 
# minus the number by the key number 
#  then convert back to real text 


# make the key strong 
# later 




#  mapping character to  number 
character_maps = {
    # Uppercase A-Z
    'A': 101, 'B': 102, 'C': 103, 'D': 104, 'E': 105,
    'F': 106, 'G': 107, 'H': 108, 'I': 109, 'J': 110,
    'K': 111, 'L': 112, 'M': 113, 'N': 114, 'O': 115,
    'P': 116, 'Q': 117, 'R': 118, 'S': 119, 'T': 120,
    'U': 121, 'V': 122, 'W': 123, 'X': 124, 'Y': 125, 'Z': 126,

    # lowercase a-z
    'a': 201, 'b': 202, 'c': 203, 'd': 204, 'e': 205,
    'f': 206, 'g': 207, 'h': 208, 'i': 209, 'j': 210,
    'k': 211, 'l': 212, 'm': 213, 'n': 214, 'o': 215,
    'p': 216, 'q': 217, 'r': 218, 's': 219, 't': 220,
    'u': 221, 'v': 222, 'w': 223, 'x': 224, 'y': 225, 'z': 226,

    # numbers
    '0': 301, '1': 302, '2': 303, '3': 304, '4': 305,
    '5': 306, '6': 307, '7': 308, '8': 309, '9': 310,

    # space
    ' ': 401,

    # common special characters
    '.': 402, ',': 403, '!': 404, '?': 405,
    ':': 406, ';': 407, "'": 408, '"': 409,
    '(': 410, ')': 411, '[': 412, ']': 413,
    '{': 414, '}': 415,

    '@': 416, '#': 417, '$': 418, '%': 419,
    '^': 420, '&': 421, '*': 422,
    '+': 423, '-': 424, '/': 425,
    '=': 426, '_': 427,

    '<': 428, '>': 429, '|': 430,
    '\\': 431,

    '\n': 432,  # newline
    '\t': 433   # tab
}
text = 'tsering dhoundup lama'

def convert_char_number(text):
    numbers = []
    for c in text:
        # now maps character to number
        c_converted_number = character_maps.get(c)
        numbers.append(c_converted_number)
    
    return numbers

def add_key(numbers,key=0):
    numbers_add_key = []
    for n in numbers:
        num_add_key = n + key
        numbers_add_key.append(num_add_key)
    return numbers_add_key
        


def convert_num_back_char(numbers):
    text = ''
    for n in numbers:
        # map back number to character 
        for k,v in character_maps.items():
            if v == n:
                text +=k
    
    return text;
    

def create_cipherText(numbers):
    return convert_num_back_char(numbers)
    

def convert_num_back_character(numbers):
    text = ''
    for n in numbers:
        # now map back number to character 
        for k,v in character_maps.items():
            if v == n:
                text += k
    print(text)



# convert character to number 
numbers = convert_char_number('tsering dhoundup lama')
# add key to number 
numbers_add_key = add_key(numbers,5)
# back to text or ciphertext
cipher_text = create_cipherText(numbers_add_key)
print(cipher_text)


