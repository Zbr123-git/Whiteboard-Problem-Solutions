#Zach Brower    8/3/2025
#Lab 11
#Creating function to check if a string is a plaindrome iteratively and recursively

def isPalindromeRecursive(string):
    if len(string) <= 1:
        return True
    elif string[0] != string[-1]:
            return False
    return isPalindromeRecursive(string[1:-1])




def isPalindromeIterative(string2):
    start = 0
    end = len(string2) - 1
    while start < end:
        if string2[start] != string2[end]:
            return False
        start += 1
        end -= 1
    return True



def main():
    x = True
    while x == True:
        userInput = input("Enter a string: ")
        try: 
            userInput = str(userInput)
            x = False
        except:
            print("Only enter as a string")
    answer = isPalindromeIterative(userInput), isPalindromeRecursive(userInput)
    print(answer)



if __name__ == "__main__":
    main()