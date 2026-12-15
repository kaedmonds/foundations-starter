
# Instructor Guide

## In Class Activity Guide

The activity given is a thoroughly bugged piece of code that should run as a calculator. Students should return a fully debugged calculator: one that functions, limits user input, and stops at the correct times. There are multiple paths to doing this!

### Instructions for Running

Before giving students this activity, make sure to have gone over:
- loops (the code uses a while loop)
    - both how to use them, and also how to write them (grammatically speaking)
- conditionals
    - this code uses if and else statements; make sure students know how to use them and when to use else vs elif vs if
-   string terminology
    - how to write an f string
    - how to write within a print statement
-  essential coding grammar
    - "=" vs "=="
    - capitalization vs non capitalization
- misc
    - ability to write in limits for user input
        - limiting users to a, b, c, or d for choosing what operation to do
        - limiting input for asking to play again ("y/n")
    -  exiting loops
        - "stop" vs "break"
     
Once you feel students are mostly confident on the above list, give them the Thonny file titled in_class_activity.py.
     
### Materials List
- Thonny file titled in_class_activity.py
- README.md
- once done, Thonny file titled in_class_activity_example.py

### Learning Goals
The main learning goal is strengthening basic coding skills, of which there are many used in this assignment. Debugging is the main one, but there needs to be proficiency in loops, strings, conditionals, and general coding grammar to debug it. This activity will help users to strengthen their familiarity with those topics. 


## Homework Guide

This homework activity is to create hangman. Students get a Thonny file with 3 functions defined, one of them being the main function. They also get a list of words, and more thorough, step by step instructions than the ones that are in the README.md file. Additionally, they get the code for an updating word display, as it is too difficult to figure out for a standard homework assignment. 

### Deliverables and Learning Goals

The students need to hand in a functional hangman game, with many limits on user input, a life counter, and the ability to play again. More specifically:
- the user needs to be limited to picking words within the given list. For my example, I made them pick an integer equal to the number of words in the list.
- there needs to be a nicely formatted entry and exit from the game (welcome message, cute drawing, etc)
- there needs to be a **functional** life counter that updates with each wrong guess.
   - when this counter hits 0, the game ends at the user's word is revealed
- there needs to be an updating list of letters that have been guessed so that if a user guesses a letter more than once they are alerted to that fact
- code needs to ask user if they want to play again
- there need to be docstrings that explain what each function does, and if needed, comments explaining further

In terms of learning goals, most of what students are working on is improving their writing skills. Specifically, they are working on these skills: 
- writing: this is the primary one, as the students are writing a hangman program
- lists: the "guessed" list in my example is where guessed letters are stored
      - this includes appending lists!
- functions: each of the word functions, how to use the main function
- more basic coding skills that are important but not the main focus like:
    - conditionals
    - loops


