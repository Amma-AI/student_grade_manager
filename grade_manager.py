students = []  # an empty list that will hold every student
next_id = 1  # the ID number to give to the next student


def get_grade(mark):  # turns a mark into a grade letter
    if mark >= 90:  # 90 and above
        return "A"
    elif mark >= 80:  # 80 up to below 90
        return "B"
    elif mark >= 70:  # 70 up to below 80
        return "C"
    elif mark >= 60:  # 60 up to below 70
        return "D"
    else:  # anything below 60
        return "E"


def show_number(mark):  # makes 92.0 look like 92, and keeps 89.5 as 89.5
    if mark == int(mark):  # is it a whole number?
        return str(int(mark))  # then drop the ".0"
    return str(mark)  # otherwise show it as it is


def add_student():  # asks for one student and saves it
    global next_id  # we want to change the ID counter made at the top

    name = input("Student name: ").strip()  # ask the name, remove extra spaces
    while name == "":  # keep asking while nothing was typed
        print("Name cannot be empty.")
        name = input("Student name: ").strip()

    while True:  # keep asking until the mark is good
        text = input("Mark (0 to 100): ").strip()  # read the mark as text
        try:  # try to turn the text into a number
            mark = float(text)
        except ValueError:  # it was a word, or nothing
            print("Please type a number, for example 75.")
            continue  # go back and ask again
        if 0 <= mark <= 100:  # is it inside the allowed range?
            break  # yes, stop asking
        print("Mark must be from 0 to 100.")  # no, such as 105 or -5

    student = {"id": next_id, "name": name, "mark": mark}  # one student record
    students.append(student)  # put the record in the list
    next_id = next_id + 1  # the next student gets a new number
    print("Added", name, "with ID", student["id"])


def show_results():  # prints the table and the summary
    if len(students) == 0:  # nothing added yet
        print("No students yet. Choose 1 to add one.")
        return  # leave the function here

    width = 12  # smallest width of the name column
    for student in students:  # make the column wider for long names
        if len(student["name"]) + 2 > width:
            width = len(student["name"]) + 2

    print()  # blank line
    print(f"{'ID':<5}{'Name':<{width}}{'Mark':>6}   Grade")  # table heading
    marks = []  # collects the marks for the summary
    for student in students:  # go through students one by one
        mark = student["mark"]
        marks.append(mark)
        print(f"{student['id']:<5}{student['name']:<{width}}{show_number(mark):>6}     {get_grade(mark)}")

    average = sum(marks) / len(marks)  # total divided by how many
    print(f"Average: {average:.1f}   Highest: {show_number(max(marks))}   Lowest: {show_number(min(marks))}")


def main():  # the menu
    while True:  # repeat until the user quits
        print()
        print("1. Add student")
        print("2. Show results")
        print("3. Quit")
        choice = input("Choose 1, 2 or 3: ").strip()
        if choice == "1":
            add_student()
        elif choice == "2":
            show_results()
        elif choice == "3":
            print("Goodbye.")
            break  # leave the loop, so the program ends
        else:  # anything else
            print("Please type 1, 2 or 3.")


try:  # start the program
    main()
except (KeyboardInterrupt, EOFError):  # user pressed Ctrl+C or Ctrl+Z
    print("\nGoodbye.")