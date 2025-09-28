import subprocess
from colored import stylize, fore


#start the tutorial
def main():
    print(f"Welcome {name()}! This is a short text-based adventure game based on the world of Genshin Impact and the board game, Game of Life.")
    print()
    print("Throughout the game, you will be given choices in colored brackets. Your path ahead depends on these choices. Here's an example question:")
    print("Have you ever heard of the game Genshin Impact before?")
    answer = input(stylize("[Yes, No] ", fore("red")))
    if choice(answer) == 0:
        print("No? Well, you don't really need any experience in playing this game to continue, but if you'd like to know more, check out this link: https://genshin.hoyoverse.com/en/home")

    #game start
    if start() == "play":
        subprocess.run(["python", "game.py"])

def name():
    name = input("Please type in your name: ")
    return name

def choice(answer):
    print()
    if answer.lower() == "yes":
        return
    if answer.lower() == "no":
        return 0

def start():
    print()
    prompt = input("Type 'play' to begin. ")
    return prompt


if __name__ == "__main__":
    main()
