
import random, time


def spin_row():
    Symbols=['🤩','🍇','🎉','🌹',' 🌚']
    return [random.choice(Symbols) for _ in range(3)]


def print_row(row):
    print("~~~~~~~~~~~~~~~~~~~~~~")
    print("  |  ".join(row))
    print("~~~~~~~~~~~~~~~~~~~~~~")

def get_payout(row, bet):
    if row[0]==row[1]==row[2]:
        print("You won the bet!")
        match row[0]:
            case '🤩':
                return bet*2
            case '🍇':
                return bet*4
            case '🎉':
                return bet*6
            case '🌹':
                return bet*8
            case '🌚':
                print("You hit the jackpot!")
                return bet*10
    return 0



def main():

    check_negative_bet=0

    print("**************")
    print("Python Slot Machine Game")
    print("Symbols: 🤩 🍇 🎉 🌹 🌚")
    balance=input('Enter how much balance you have:')

    while balance.isdigit()==False:
        balance=input('Enter how much balance you have in digits, it should not be negative or 0:')
    print("**************")

    balance=int(balance)

    while balance>0:
        print(f"Current balance: {balance}")
        bet=input('Enter how much bet:')

        if bet[0]=='-':
            bet=bet[1:]
            check_negative_bet=1
        elif bet==' ':
            bet=input('Enter how much bet in digits:')
            pass
        else:
            check_negative_bet=0

        while not bet.isdigit():
            if bet[0] == '-':
                bet = bet[1:]
                check_negative_bet = 1
                break
            else:
                bet=input('Enter how much bet in digits:')

        bet=int(bet)

        if check_negative_bet==1:
            bet=bet*-1

        if bet>balance:
            print("Insufficient funds")
            continue

        if bet<=0:
            print("Bet cannot be lower or equal to 0")
            continue

        balance-=bet

        row=spin_row()     #using spin_row(), we generate 3 random symbols within a list row
        print("Spinning.",end='')

        for i in range(1,3):
            time.sleep(1)
            print('.',end='')
        time.sleep(1)

        print("\n")
        print_row(row)

        payout= get_payout(row, bet)
        if payout>0:
            print(f"You won ${payout}!")
        else:
            print("Sorry, you lost this round!")

        balance += payout

        play_again=input('Do you want to play again?(y/n):')
        play_again=play_again.lower()
        if play_again=='n':
            break

    print("********************************************************")
    print(f"Game Over! Your final balance is ${balance:.2f}")
    print("********************************************************")
if __name__ == '__main__':
    main()