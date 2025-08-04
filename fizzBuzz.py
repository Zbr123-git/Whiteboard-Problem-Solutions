#Zach Brower    8/3/2025
#Lab 11
#Creating functions to print fizz, buzz, bazz, or fizzbuzz using different methods

def fizzBuzzDict(n):
    #CITATION: URL - https://www.enjoyalgorithms.com/blog/fizz-buzz-problem
    #CITATION: AUTHOR - Gautam, Shubham
    #CITATION: DATE WRITTEN -
    #CITATION: DATE ACCESSED - 8/4/2025
    output = []
    fizz_buzz = {3: "Fizz", 5: "Buzz", 7: "Bazz"}
    for i in range(1, n+1):
        s = ""
        for key in fizz_buzz:
            if i % key == 0:
                s += fizz_buzz[key]
        if s:
            output.append(s)
    return output


def fizzBuzzModulus(n):
    #CITATION: URL - https://www.enjoyalgorithms.com/blog/fizz-buzz-problem
    #CITATION: AUTHOR - Gautam, Shubham
    #CITATION: DATE WRITTEN -
    #CITATION: DATE ACCESSED - 8/4/2025
    output = []
    for i in range(1, n + 1):
        if (i % 3 == 0) and (i % 5 == 0):
            output.append("FizzBuzz")
        elif (i % 3) == 0:
            output.append("Fizz")
        elif (i % 5) == 0:
            output.append("Buzz")
        elif (i % 7) == 0:
            output.append("Bazz")
    return output
    




def main():
    x = True
    while x == True:
        userInput = input("Enter an integer: ")
        try: 
            userInput = int(userInput)
            x = False
        except:
            print("Only enter as a integer")
    answer = fizzBuzzModulus(userInput), fizzBuzzDict(userInput)
    print(answer)




if __name__ == "__main__":
    main()