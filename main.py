import pandas

nato_data=pandas.read_csv("./nato_phonetic_alphabet.csv")
nato_dict={row.letter:row.code for (index, row) in nato_data.iterrows()}

def convert_word_to_nato(word):
    word=word.upper()
    letters=[a for a in word]
    try:
        output=[nato_dict[a] for a in letters]
        print(output)
    except KeyError as k:
        word=input("Only letters are allowed. Type a word to convert")
        convert_word_to_nato(word)

word=input("type a word to convert")
convert_word_to_nato(word)