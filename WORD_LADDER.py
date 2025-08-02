from collections import deque
from nltk.corpus import wordnet
import time

# Load words from WordNet
word_list = set(wordnet.words())

def get_neighbors(word):
    """
    Function to find all valid neighbors of a word.
    """
    neighbors = []
    for i in range(len(word)):
        for char in 'abcdefghijklmnopqrstuvwxyz':
            new_word = word[:i] + char + word[i+1:]
            if new_word in word_list and new_word != word:
                neighbors.append(new_word)
    return neighbors

def find_word_ladder(start_word, end_word):
    """
    Function to find the shortest word ladder between two words.
    """
    if start_word not in word_list or end_word not in word_list:
        return "Words not found in dictionary."

    queue = deque([(start_word, [start_word])])
    visited = set([start_word])

    while queue:
        current_word, ladder = queue.popleft()
        if current_word == end_word:
            return ladder
        for neighbor in get_neighbors(current_word):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, ladder + [neighbor]))

def get_word_meaning(word):
    """
    Function to get the meaning of a word using WordNet.
    """
    synsets = wordnet.synsets(word)
    if synsets:
        return synsets[0].definition()
    else:
        return "Meaning not found."

def print_animation(message):
    """
    Function to print an animated message.
    """
    animation = "|/-\\"
    for i in range(10):
        time.sleep(0.1)
        print("\r" + animation[i % len(animation)], message, end='', flush=True)

def main():
    print("Welcome to the Word Ladder Game!")
    start_word = input("Enter start word: ").lower()
    end_word = input("Enter end word: ").lower()

    print(f"\nStarting with '{start_word}'.")
    ladder = [start_word]
    for i in range(len(start_word)):
        hint = ", ".join(get_neighbors(ladder[-1]))
        next_word = input(f"Enter the next word in the ladder (hint: {hint}): ").lower()
        if next_word in get_neighbors(ladder[-1]):
            ladder.append(next_word)
            print(f"Current ladder: {ladder}")
            print("Meaning of the word:", get_word_meaning(next_word))
            if next_word == end_word:
                print("\nCongratulations! You completed the word ladder Your an  eloquentt.")
                print_animation("Great job! You found the word in the shortest path.")
                break
        else:
            print("Invalid word. Try again.")

    if ladder[-1] != end_word:
        print("You didn't complete the ladder, but let's continue the game! with an end words")
        while ladder[-1] != end_word:
            next_word = input("Enter the next word in the ladder: ").lower()
            if next_word in get_neighbors(ladder[-1]):
                ladder.append(next_word)
                print(f"Current ladder: {ladder}")
                print("Meaning of the word:", get_word_meaning(next_word))
                if next_word == end_word:
                    print("\n\033[92mCongratulations! You found the word ladder.Your an Eloquent\033[0m")
                    break
            else:
                print("Invalid word. Try again.")

if __name__ == "__main__":
    main()
