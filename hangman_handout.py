<<<<<<< HEAD
#hangman game

#user input block

=======
>>>>>>> 6af319d (prototype 2 first commit)

#given these words
words = ['frog', 'anchor', 'velvet', 'lantern', 'ember', 'meadow', 'cinder', 'fable', 'harbor', 'quartz', 'prism', 'whisper', 'cobalt', 'clove', 'caterpillar']


<<<<<<< HEAD
def pick_word():
=======
def pick_word(words):
    '''docstring here'''
>>>>>>> 6af319d (prototype 2 first commit)
    pass
#create a function that makes the user pick a word from the list. think about indices!
#make sure to limit user input when picking words



def _guess_():
<<<<<<< HEAD
    pass
#make sure to set up life counter in this section
=======
    '''docstring here'''
    #set up a lives function here
    
    #giving you this because it's hard to figure out!
    while lives>0:
        display_word = [letter if letter in guessed else "_" for letter in word_pick]
        print()
        print("Word:"," ".join(display_word))
    pass
#make sure to set up life counter in this section that is dependent on the length of the word chosen
>>>>>>> 6af319d (prototype 2 first commit)
#make sure to set up different sections with resulting actiosn depending on the letters they pick
#include a list of the letters they have picked, either printed or stored
    #this list needs to be appended with every letter guessed!
            
            
def main():
<<<<<<< HEAD
    pass
=======
    '''docstring here'''
    pass
#hint! to make sure the user can play multiple times, put the whole main function in a loop!
>>>>>>> 6af319d (prototype 2 first commit)
    
if __name__ == "__main__":
    main()
    
