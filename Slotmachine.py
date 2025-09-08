import random

MAX_LINES = 3
MAX_BET = 1000
MIN_BET = 1 #Constants

ROWS = 3
COLS = 3

symbols_count = {
    "A": 2,
    "B": 4,
    "C": 6,
    "D": 8
}

symbols_value = {
    "A": 8,
    "B": 6,
    "C": 4,
    "D": 2
}

def get_slot_machine_spin(rows, cols, symbols):
    all_symbols = []
    for symbol, symbol_count in symbols.items():
        for _ in range(symbol_count):
            all_symbols.append(symbol)

    columns = []
    for _ in range(cols):
        column = []
        current_symbols = all_symbols[:] # Create a copy of all_symbols
        for _ in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)
        columns.append(column)
    return columns #[['C', 'D', 'B'], ['B', 'C', 'D'], ['A', 'D', 'C']] looks smtg like that for now

def print_slot_machine(columns):
    for row in range(len(columns[0])): #counts the number of rows by checking the number of elements in the first column
        for i, column in enumerate(columns):
            if i != len(columns) - 1: #if i doesn't equal to number of columns -1
                print(column[row], end=" | ") #print the symbol at the current row of this column
            else:
                print(column[row], end="")
        print() #Space and enter new line

def check_winnings(columns, lines, bet, symbols):
    winnings = 0
    winning_lines = []
    for line in range(lines): #go up to number lines user bet on
        symbol = columns[0][line] #Get the symbol from the first column at the current line
        for column in columns:
           symbol_to_check = column[line] #Get the symbol from the current column at the current line
           if symbol_to_check != symbol:
                break
        else: #If we didn't break, it means all symbols are equal
            winnings += bet * symbols[symbol] #Add winnings based on the bet and the symbol's value
            winning_lines.append(line + 1) #Store the winning line (1-indexed)
    
    return winnings, winning_lines

def deposit():
    while True: #While loop to make sure it doesn't loop forever
        amount = input("How much would you like to deposit? $")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                break
            else:
                print("Amount must be greater than 0.")
        else:
            print("Please enter a valid number.")
    return amount                

def get_number_of_lines():
    while True:
        lines = input("How much lines would you like to bet on (1-" + str(MAX_LINES) + ")? ")
        if lines.isdigit():
            lines = int(lines)
            if 1 <= lines <= MAX_LINES:
                break
            else:
                print("Enter a valid number of lines (1-" + str(MAX_LINES) + ").")
        else:
            print("Please enter a valid number.")
    return lines              

def get_number_of_bets():
    while True:
        bet = input(f"How much would you like to bet on each line (between ${MIN_BET} and ${MAX_BET})? $")
        if bet.isdigit():
            bet = int(bet)
            if MIN_BET <= bet <= MAX_BET:
                break
            else:
                print(f"Bet must be between ${MIN_BET} and ${MAX_BET}.")
        else:
            print("Please enter a valid number.")
    return bet

def spin(balance):
    lines = get_number_of_lines()
    while True:
        bets = get_number_of_bets()
        total_bets = bets * lines

        if total_bets > balance:
            print(f"You do not have enough balance to place this bet. Your current balance is ${balance}.")
        else:
            break
    print(f"You are betting ${bets} on {lines} number of lines. Your total bet is ${total_bets}.")

    slots = get_slot_machine_spin(ROWS, COLS, symbols_count)
    print_slot_machine(slots)
    winnings, winning_lines = check_winnings(slots, lines, bets, symbols_value)
    print(f"you won ${winnings}.")
    print(f"you won on lines:", *winning_lines)
    return winnings - total_bets

def main():
    balance = deposit()
    while True:
        print(f"Your current balance is ${balance}.")
        if balance <= 0:
            print("You have no balance left. Please deposit more money to continue playing.")
            break
        play = input("Press Enter to play (or type 'q' to quit): ")
        if play == 'q':
            break
        balance += spin(balance)

main()