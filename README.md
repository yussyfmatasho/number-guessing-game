Number Guessing Game (Python)

A simple and fun Python number guessing game where the computer chooses a random number within a user-defined range, and the player tries to guess it.  
The game automatically calculates the maximum number of attempts using **binary search logic**, making it more interesting and efficient.


Features

- User chooses lower and upper bounds  
- Random number is generated within the chosen range  
- Maximum number of guesses is calculated using binary search  
- Shows hints (“too high”, “too small”)  
- Detects when the user wins and shows attempts count  
- Ends the game if the player runs out of guesses  


How the game works

1. The user enters a lower and upper number.  
2. The program generates a random number inside this range.  
3. Using the formula of binary search, the game determines how many attempts the user will get.  
4. The user tries to guess the number.  
5. After each guess, the game tells whether the guess is too high or too low.  
6. The game ends when:
   - the user guesses correctly 🎉  
   - or runs out of attempts ❌  


Binary Search Logic

The number of attempts is calculated by repeatedly dividing the range in half.

