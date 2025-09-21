import random
from game_data import data
from art import logo


def format_data(account):
    account_name = account["name"]
    account_description = account["description"]
    account_country = account["country"]

    return f"{account_name},a {account_description},from {account_country}"


def check_answer(guess, a_followers, b_followers):
    if a_followers > b_followers:
        return guess == "a"
    else:
        return guess == "b"


print(logo)
score = 0
game_should_continue = True

account_b = random.choice(data)
while game_should_continue:
    account_a = account_b
    account_b = random.choice(data)

    if account_a == account_b:
        account_b = random.choice(data)

    print(f"Compare A: {format_data(account_a)}")
    print(f"Against B {format_data(account_b)}")

    guess = input("Which has more followers A or B.").lower()

    print("\n"*20)
    print(logo)

    isCorrect = check_answer(
        guess, account_a['follower_count'], account_b['follower_count'])

    if isCorrect:
        score += 1
        print(f"You're right current score {score}")
    else:
        print(f"Sorry. Wrong answer you lost. Score:{score}")
        game_should_continue = False
