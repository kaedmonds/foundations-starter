#hangman game


#given these words

#user input block

words = ['frog', 'anchor', 'velvet', 'lantern', 'ember', 'meadow', 'cinder', 'fable', 'harbor', 'quartz', 'prism', 'whisper', 'cobalt', 'clove', 'caterpillar']

def pick_word(words):
    word_num = int(input("give me a number 1-15: "))
    word_pick = words[word_num-1]
    
    if 1<= word_num <=15:
        print("wrong type of input! try an integer next time. :)")
        print('goodbye')
        break
    else:
        print(f"Welcome to hangman! You've picked word number {word_num}; good luck guessing! This word has {len(word_pick)} letters. You have five lives.")
        return word_pick


def _guess_(word_pick):
    lives = 5
    guessed = []
    while lives >0:
        guess = input("give me a letter: ")
        
        if guess in guessed:
            print("you've already guessed this letter!")
        
        guessed.append(guess)
        
        if guess not in word_pick:
            lives -= 1
            print(f"not quite... you now have {lives} lives.")
            
        elif guess in word_pick:
            print(f'good job! that letter is in the ___ position.')
        
        else:
            print("girl what did you just input. try again.")
    
    if lives == 0:
        print(f'good try! your word was: {word_pick}')
            
            
def main():
    picked_word = pick_word(words)
    _guess_(picked_word)
    
if __name__ == "__main__":
    main()
    
    
#need to make sure if there are multiple places that the letter goes that that works

    