def to_morse_code(to_code):
    coded = ''
    code_dict = {
        'A': '. - ',
        'B': '- . . . ',
        'C': '- . - . ',
        'D': '- . . ',
        'E': '. ',
        'F': '. . - . ',
        'G': '- - . ',
        'H': '. . . . ',
        'I': '. . ',
        'J': '. - - - ',
        'K': '- . - ',
        'L': '. - . . ',
        'M': '- - ',
        'N': '- . ',
        'O': '- - - ',
        'P': '. - - . ',
        'Q': '- - . -',
        'R': '. - . ',
        'S': '. . . ',
        'T': '- ',
        'U': '. . - ',
        'V': '. . . - ',
        'W': '. - - ',
        'X': '- . . - ',
        'Y': '- . - - ',
        'Z': '- - . . ',
        '1': '. - - - - ',
        '2': '. . - - - ',
        '3': '. . . - - ',
        '4': '. . . . -',
        '5': '. . . . . ',
        '6': '- . . . . ',
        '7': '- - . . . ',
        '8': '- - - . . ',
        '9': '- - - - . ',
        '0': '- - - - - ',
        ' ': ' '
    }
    for char in to_code:
        if char in code_dict:
            coded += code_dict[char] + ' '

    return coded

def decode(coded):
    decoded = ''
    decoded_dict = {
        '. -': 'A',
        '- . . .': 'B',
        '- . - .': 'C',
        '- . .': 'D',
        '.': 'E',
        '. . - .': 'F',
        '- - .': 'G',
        '. . . .': 'H',
        '. .': 'I',
        '. - - -': 'J',
        '- . -': 'K',
        '. - . .': 'L',
        '- -': 'M',
        '- .': 'N',
        '- - -': 'O',
        '. - - .': 'P',
        '- - . -': 'Q',
        '. - .': 'R',
        '. . .': 'S',
        '-': 'T',
        '. . -': 'U',
        '. . . -': 'V',
        '. - -': 'W',
        '- . . -': 'X',
        '- . - -': 'Y',
        '- - . .': 'Z',
        '. - - - -': '1',
        '. . - - -': '2',
        '. . . - -': '3',
        '. . . . -': '4',
        '. . . . .': '5',
        '- . . . .': '6',
        '- - . . .': '7',
        '- - - . .': '8',
        '- - - - .': '9',
        '- - - - -': '',
        '': ' '
    }
    coded_letters_list = to_decode.split('  ')
    for index in coded_letters_list:
        decoded += decoded_dict[index]
    return decoded

def wrong_characters(to_code: str) -> bool:
    char_list = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '_', '=', '|', '<',
                 '?', '~', '`', '[', ']', '{', '}', '>', ',', '.']
    for char in to_code:
        if char in char_list:
            return True
        else:
            return False

def abc_in_code(code: str) -> bool:
    morse_code_list = ['.', '-', ' ']
    for char in code:
        if char not in morse_code_list:
            return True

    return False
go = True
while go:
    choice = input('Do you want to encode or decode or Stop to end?  \n').upper()
    if choice == 'ENCODE':
        to_code = input('What would you like to code? ("Stop" to end)  \n').upper()
        if to_code == 'STOP':
            go = False
        else:
            if wrong_characters(to_code):
                print('Wrong characters! Please only use letters.')
            else:
                print(to_morse_code(to_code))
    elif choice == 'DECODE':
        to_decode = input('What would you like to decode? ("Stop" to end)  \n').upper()
        if to_decode == 'STOP':
            go = False
        else:
            if abc_in_code(to_decode):
                print('Morse Code only has dots and dashes! Please Try again.')
            else:
                print(decode(to_decode))
    elif choice == 'STOP':
        go = False
    else:
        print('You should really listen to directions more....')