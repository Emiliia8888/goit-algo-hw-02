import collections


def check_palindrome(text: str):

    deque = collections.deque()
    for char in text:
        if char.isalpha():
            deque.append(char.lower())

    while len(deque) >= 2:
        if not deque.popleft() == deque.pop():
            return False

    return True


def do_check(text: str):
    is_palindrome = check_palindrome(text)
    print(f"{text}: {is_palindrome}")


def main():
    do_check("Я несу гусеня")
    do_check("the")
    do_check("level")
    do_check("Kayak")
    do_check("Deed")
    do_check("ротатор")
    do_check("Emily")
    do_check("Dad")
    do_check("Де помити мопед?")



if __name__ == "__main__":
    main()