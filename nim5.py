import random
    
# Used to display the move made by the player or the CPU
def printMove(currentPlayer, stickQuantity, row): 
    stickStatement = ' sticks from row '
    if stickQuantity == 1: 
        stickStatement = ' stick from row '
    print(currentPlayer + ' takes ' + str(stickQuantity) + stickStatement + str(row) + '.')

# Makes player input a valid options out of the correct options available
def inputCorrect(prompt, validOptions, additionalStatement = ''):
    getInput = input(prompt)
    while not getInput.lower() in map(str,validOptions):
        if len(validOptions) == 1:
            print(additionalStatement + 'The only valid option is ' + str(validOptions[-1]))
        else:
            # Turns the valid options into a string
            print(additionalStatement + 'Please input a valid option ' + ', '.join(map(str, validOptions[:-1])) + ' or ' + str(validOptions[-1])) # Separates the options by commas and the last one by the word or
        getInput = input(prompt)
        print('\n')
    return getInput

playerName = input('\nWelcome to Nim! \nEnter your name: ')
while playerName.strip() == '': 
    playerName = input('\nPlease enter your name: ')

players = [playerName, 'The CPU']
win = 0 
loss = 0 
repeatGame = True

# Repeats game till player no longer wants to play
while repeatGame == True: 
    stickList = [1, 3, 5, 7] 
    currentPlayer = random.choice(players) # Randomly chooses if the CPU or the player will go first
    print('The game is starting ' + currentPlayer + ' will be going first!')

    # Continues the game until there are no sticks left
    while sum(stickList) > 0: 

        # Returns a list of the valid row choice options
        rowChoiceList = [1, 2, 3, 4] 
        for index, nums in enumerate(stickList): 
            if nums == 0:
                del rowChoiceList[index + len(rowChoiceList) - 4] 

        # Displays current state of the game
        print('\n')
        for index, nums in enumerate(stickList):
            print(str(index + 1) + '. ' + ('| ' * nums).center((max(stickList) + 8), ' ')) # Prints the row number and the sticks, making sure they are evenly spaced

        # Players move
        if currentPlayer == playerName:
            row = inputCorrect('Select which row you would like to take sticks from? ', rowChoiceList)
            sticks = inputCorrect('Input the amount of sticks you would like to take from your selected row? ', list(range(1, stickList[int(row) - 1] + 1)), 'You have selected row ' + str(row) + '\n')

        # The CPU's move
        elif currentPlayer == 'The CPU': 
            row = random.choice(rowChoiceList) # Randomly chooses an available row
            sticks = random.randint(1, (stickList[int(row) - 1])) # Randomly chooses a number of sticks to take, that is within the range of how many sticks are in that row
            
        # Updates the stickList
        stickList[int(row) - 1] = stickList[int(row) - 1] - int(sticks)
        
        # Print move made by the current player
        printMove(currentPlayer, sticks, row)

        # Swaps who the current player is 
        currentPlayer = players[players.index(currentPlayer) - 1]

    # Adds a win or loss depending on if player won
    if currentPlayer == playerName: 
        win += 1 
    elif currentPlayer == 'The CPU': 
        loss += 1

    # Determines if player wants to play again
    print('\nGame finished! \nWinner is ' + currentPlayer + '\n')
    replay = inputCorrect('Would you like to play again? (y/n): ', ['y','n'], 'Please input a valid answer \n')
    if replay == 'n':
        repeatGame = False
   
    print('\nYou have won ' + str(win) + ' time(s) and lost ' + str(loss) + ' time(s). \n')