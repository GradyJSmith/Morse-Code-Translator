def to_morse(english):
    translation = ''
    english_dict = {'a': '.-', 'b': '-...', 'c': '-.-.', 'd': '-..', 'e': '.', 'f': '..-.',
                'g': '--.', 'h': '....', 'i': '..', 'j': '.---', 'k': '-.-', 'l': '.-..',
                'm': '--', 'n': '-.', 'o': '---', 'p': '.--.', 'q': '--.-', 'r': '.-.',
                's': '...', 't': '-', 'u': '..-', 'v': '...-', 'w': '.--', 'x': '-..-',
                'y': '-.--', 'z': '--..', ' ':'/', ',':'','.':''}
    letters = [*english]
    for letter in letters:
        try:
            equivalent = english_dict[letter]
        except KeyError:
            equivalent = '?'
        translation += equivalent+' '
    return translation

loop = True
while loop:
    print("Enter your text below:")
    user_input = input()
    morse_output = to_morse(user_input)
    print("Morse code translation:")
    print(morse_output)

    print("Would you like to restart? (yes/no)")
    loop_response = input().lower()
    if loop_response == "yes":
        continue
    else:
        loop = False
