
from data import data
import random

def format_data(a):
    a_n=a["name"]
    a_d=a["description"]
    a_c=a["country"]

    return f"{a_n},{a_d},{a_c}"

def check_answer(user_guess,a_followers,b_followers):
    if a_followers > b_followers:
        return user_guess == "a"
    else:
        return user_guess == "b"



print("Welcome to Higher Lower Game")
score=0
game_continue=True
ab=random.choice(data)

while game_continue:

    aa=ab
    ab=random.choice(data)

    if aa == ab:
        ab=random.choice(data)

    print(f"Compare A: {format_data(aa)}.")
    print("VERSUS")
    print(f"Compare B: {format_data(ab)}.")


    g=input("Who has more followers? type 'A' or 'B' ").lower()
    print("\n"*25)

    a_f_c=aa["follower_count"]
    b_f_c=ab["follower_count"]

    is_correct=check_answer(g, a_f_c, b_f_c)

    if is_correct:
        score += 1
        print("U are right")
    else:
        print(f"Wrong. score is {score}")
        game_continue =False






























