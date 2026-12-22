def from_morse(morse):
    translation = ''
    morse_dict = {".-":'a',"-...":'b',"-.-.":'c',"-..":'d',".":'e',"..-.":'f',"--.":'g',"....":'h',
              "..":'i',".---":'j',"-.-":'k',".-..":'l',"--":'m',"-.":'n',"---":'o',".--.":'p',
              "--.-":'q',".-.":'r',"...":'s',"-":'t',"..-":'u',"...-":'v',".--":'w',"-..-":'x',
              "-.--":'y',"--..":'z'," ":'','/':' '}
    codes = morse.split(' ')
    for code in codes:
        try:
            equivalent = english_dict[letter]
        except KeyError:
            equivalent = '?'
        translation += equivalent+' '
    return translation

loop = True
while loop:
    morse_input = input("Input the morse code to be translated, with spaces between the different sequences: ")
    english_output = from_morse(morse_input)
    print("English translation:")
    print(english_output)

    print("Would you like to restart? (yes/no)")
    loop_response = input().lower()
    if loop_response == "yes":
        continue
    else:
        loop = False
