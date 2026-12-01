# Amira Batekh
# ISCI 1117

# TEST2-Q4

# calculate average

def calc_average(test1, test2, test3, test4, test5):
    average = (test1 + test2 + test3 + test4 + test5) / 5
    return average


# function to determine letter grade

def determine_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


# ask user for five test scores

test1=float(input("Enter test 1 score: "))
test2=float(input("Enter test 2 score: "))
test3=float(input("Enter test 3 score: "))
test4=float(input("Enter test 4 score: "))
test5=float(input("Enter test 5 score: "))

# calculate average

average=calc_average(test1, test2, test3, test4, test5)

# letter grades

print(f"Test 1 grade: {determine_grade(test1)}")
print(f"Test 2 grade: {determine_grade(test2)}")
print(f"Test 3 grade: {determine_grade(test3)}")
print(f"Test 4 grade: {determine_grade(test4)}")
print(f"Test 5 grade: {determine_grade(test5)}")

# average

print(f"Average test score: {average:.2f}")
