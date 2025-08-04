#Zach Brower    8/3/2025
#Lab 11
#Creating function to print a reverse string iteratively and recursively

def reverseRecursive(string):
    if len(string) == 0:
        return ""
    return string[-1] + reverseRecursive(string[:-1])


def reverseIterative(string):
    newString = ""
    for i in reversed(string):
        newString += i
    return newString




def main():
    x = True
    while x == True:
        userInput = input("Enter a string: ")
        try: 
            userInput = str(userInput)
            x = False
        except:
            print("Only enter as a string")
    answer = reverseIterative(userInput), reverseRecursive(userInput)
    print(answer)



if __name__ == "__main__":
    main()