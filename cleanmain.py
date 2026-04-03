morse_code_dict = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..',
    'E': '.', 'F': '..-.', 'G': '--.', 'H': '....',
    'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.',
    'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
    'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..',
    '0': '-----', '1': '.----', '2': '..---',
    '3': '...--', '4': '....-', '5': '.....',
    '6': '-....', '7': '--...', '8': '---..', '9': '----.',
    ' ': '/'
}

reverse_morse_dict = {code: letter for letter, code in morse_code_dict.items()}

def text_to_morse(text):
    return ' '.join(morse_code_dict.get(char, '?') for char in text.upper())

def morse_to_text(morse):
    return ''.join(reverse_morse_dict.get(code, '?') for code in morse.split())

if __name__ == "__main__":
    print("1. Text to Morse\n2. Morse to Text")
    choice = input("Enter 1 or 2: ").strip()

    if choice == '1':
        print("-------- TEXT TO MORSE CONVERTER --------")
        text = input("Enter any text: ")
        print(f"Morse Code: {text_to_morse(text)}")

    elif choice == '2':
        print("-------- MORSE TO TEXT CONVERTER --------")
        morse = input("Enter Morse code: ")
        print(f"Text: {morse_to_text(morse)}")

    else:
        print("Invalid choice. Please enter 1 or 2.")

    print("Thank You 💖")