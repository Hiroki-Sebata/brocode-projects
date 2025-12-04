import random,time
def spin_row():
    symbols = ['🐬','🦑','🦢','🦄']
    slot = [ random.choice(symbols) for x in range(3) ]
    return slot
def print_row(row):
    print("shuffling...")
    time.sleep(1)
    print((" ".join(row)))

def get_payout(row,bet):
    payout = 0
    if row[0]== row[1] == row[2]:
        match row[0]:
            case '🐬':
                payout = bet+ (bet*0.5)
            case '🦑':
                balance = bet + (bet * 1)
            case '🦢':
                payout = bet + (bet * 1.5)
            case '🦄':
                payout = bet + (bet*5)
            case _:
                payout = 0
    return payout

def main():
    balance = 100
    print("".center(50,"*"))
    print("Welcome to Python slots".center(50, "-"))
    print("Symbols: 🐬🦑🦢🦄😁".center(50))
    print("".center(50,"*"))

    while balance > 0:
        print(f"Your current balance: {balance}")
        bet = input("Place your bet amount: ")

        if not bet.isdigit():
            print("enter the numbers")
            continue
        bet = float(bet)

        if bet >= balance:
            print("your balance is too low")
            continue

        if bet <=0:
            print("your bet must be higher than 0")
            continue

        balance-=bet

        row = spin_row()
        print_row(row)
        payout = get_payout(row,bet)
        balance += payout
        if payout > 0:
            print("*".center(50))
            print(f"You won {payout}")

        elif payout == 0:
            print("*".center(50))
            print("You lost")


        choice = input("Do you want to play again? (Y/N)").upper()
        if choice != "Y":
            break

if __name__ == "__main__":
    main()