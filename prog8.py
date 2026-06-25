#match case statements- this is similar to switch case statements in c++


day=input("Enter the day of the week : ")

match day:
    case "Monday":
        print("Its a monday")
    case "Tuesday":
        print("Its a tuesday")
    case "Wednesday":
        print("Its a wednesday")
    case "Thursday":
        print("Its a thursday")
    case "Friday":
        print("Its a friday")

    case _:
        print("Its a weekend")



#another variant to check weekend

match day:
    case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday" :
        print("Its a weekday")
    case "Saturday" | "Sunday" : 
        print("Its a weekend")
    case _:
        print("Invalid input")


#another variant of match case

subject=input("Enter the subject : ")
score=int(input("Enter the score : "))

match subject:
    case "Physics" | "Chemistry" if score>=80:
        print("Good in Science")
    case "English" if score >=80:
        print("Good in English")
    case "Maths" if score>=80:
        print("Good in Maths")
    case _:
        print("Not good in anything ")
