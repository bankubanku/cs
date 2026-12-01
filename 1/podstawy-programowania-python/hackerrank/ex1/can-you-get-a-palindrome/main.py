# returns palindrome
def makePalindrome(word): 
    palindrome = ""
    for i in range(len(word)-1, -1, -1):
        palindrome += word[i]

    return palindrome


# checks on which letter palindrome fails
# needs testing 
def wherePalindromeFails(word):
    palindrome = makePalindrome(word)
    for i in range(len(word)-1):
        if word[i] != palindrome[i]:
            return i
    return -1

# checks if given word can be a palindrome if up to two chars are deleted
# needs testing 
def canBePalindrome(word):
    word = word.lower()

    for _ in range(3):
        whereErr = wherePalindromeFails(word)
        if whereErr == -1:
            return True
        else:
            word = word[:whereErr] + word[whereErr + 1]
    return False



def main():
    if canBePalindrome("accccaaaaaaaaaaaa"):
        print("YES")
    else:
        print("NO")


if __name__ == "__main__":
    main()
