
words = ['frog', 'anchor', 'velvet', 'lantern', 'embark', 'meadow', 'flower', 'fable', 'harbor', 'quartz', 'prism', 'whisper', 'plant', 'clove', 'caterpillar']

def pick_word(words):
    '''this code asks the user to input an integer between 1 and 15, which corresponds to the above list. it then details the game they are playing and also how many letters and lives they have.'''
    word_num = int(input("give me a number 1-15: "))    
    
    if 1<= word_num <= 15:
        word_pick = words[word_num-1]
        print(f"Welcome to hangman! You've picked word number {word_num}; good luck guessing! This word has {len(word_pick)} letters. You have {len(word_pick)} lives.")
        return word_pick
    
    else:
        print("wrong type of input! try an integer in range next time. :)")
        exit



def _guess_(word_pick):
    lives = len(word_pick)
    guessed = []
    
    while lives >0:
        
        display_word = [letter if letter in guessed else "_" for letter in word_pick]
        print()
        print("Word:"," ".join(display_word))
        
        guess = input("give me a letter: ")
        
        if guess in guessed:
            print("you've already guessed this letter!")
        
        guessed.append(guess)
        
        if guess not in word_pick:
            lives -= 1
            print(f"not quite... you now have {lives} lives.")
            
        elif guess in word_pick:
            for index, letter in enumerate(word_pick):
                if letter == guess:
                    print(f'good job! that letter is in position {index}.')
        else:
            print("girl what did you just input. try again.")
    
    if lives == 0:
        print(f'good try! your word was: {word_pick}')

            
def main():
    while True:
        picked_word = pick_word(words)
        _guess_(picked_word)
        
        again = input('do you want to play again? y/n ')
        if again != 'y':
            print('goodbye!')
            break
        else:
            continue
    
if __name__ == "__main__":
    main()
    
    