def get_student_id():
    """
    Prompt the user until they enter a valid student id.

    Parameters:
    no parameters

    Returns:
    - int: The integer entered by the user
    """

    while True:
        student_id = input("Please enter student id: ")
        if student_id.isdigit() and len(student_id) == 8:
            return student_id
        print("ERROR: Student ID must be exactly 8 digits.")

def get_student_email():
    """
    Prompt the user until they enter a valid email address.

    Parameters:
    no parameters

    Returns:
    - str: The string entered by the user
    """

    while True:
        email = input("Please enter student's email address: ")

        if "@" not in email or "." not in email:
            print("ERROR: Email must contain both '@' and '.'.")
            continue

        parts = email.split("@")

        if len(parts) != 2:
            print("Error: Email must contain only one '@'.")
            continue

        username = parts[0]
        domain = parts[1]

        if username == "":
            print("ERROR: Email must have username before '@'.")
            continue

        if domain == "":
            print("ERROR: Email must have domain after '@'.")
            continue

        return email
    
def validate_string_input(prompt):
    """
    Prompt the user until they enter a valid alphabet input.

    Parameters:
    - prompt (str): The message displayed to the user

    Returns:
    - str: The string entered by the user
    """

    while True:
        text = input(prompt).strip()
        if text == "":
            print("ERROR: This field cannot be empty.")
            continue
        
        contain_number = False
        for characters in text:
            if characters.isdigit():
                contain_number = True
                break
        
        if contain_number:
            print("ERROR: Name cannot contain numbers.")
            continue
        
        return text

def validate_integer_input(prompt):
    """
    Prompt the user until they enter a valid integer input.

    Parameters:
    - prompt (str): The message displayed to the user

    Returns:
    - int: The number entered by the user
    """

    while True:
        number = input(prompt).strip()
        if number == "":
            print("ERROR: This field cannot be empty.")
            continue
        
        contain_alphabet = False
        for characters in number:
            if characters.isalpha():
                contain_alphabet = True
                break
        
        if contain_alphabet:
            print("ERROR: This field cannot contain alphabet.")
            continue
        
        #check for decimal
        if float(number) - float(number)//1 != 0:
            print("ERROR: Please enter an integer.")
            continue
        
        return int(number)

def validate_float_input(prompt):
    """
    Prompt the user until they enter a valid float input.

    Parameters:
    - prompt (str): The message displayed to the user

    Returns:
    - float: The number entered by the user
    """

    while True:
        number = input(prompt).strip()
        if number == "":
            print("ERROR: This field cannot be empty.")
            continue
        
        contain_alphabet = False
        for characters in number:
            if characters.isalpha():
                contain_alphabet = True
                break
        
        if contain_alphabet:
            print("ERROR: This field cannot contain alphabet.")
            continue
        
        return float(number)
    
while True:
    print(f" 1) Add a new student \n 2) Add a new course \n 3) Record student marks \n 4) Display individual student performance \n 5) Display course performance summary \n 6) Export performance report \n 7) Exit")
    selection = input("Please enter your selection (1-7): ")

    #enter student detais (ID, Name, Email) into students.txt file
    if int(selection) == 1:
        with open(r'D:\javaProject 1\data\students.txt','a') as students_detail:

            student_id = get_student_id()
            student_name = validate_string_input("Please enter student name: ")
            email = get_student_email()
            profile = "\n" + str(student_id) + "," + student_name + "," + email 

            students_detail.write(profile)

    #enter course details (ID, name) into the courses.txt file
    elif int(selection) == 2:
        with open(r'D:\javaProject 1\data\courses.txt','a') as courses:

            course_id = validate_integer_input("Please enter the course ID: ")
            course_name = validate_string_input("Please enter the course name: ")

            courses.write("\n" + str(course_id) + ", " + course_name)

    #enter student's grade (Student ID, Course Name, Marks, Letter Grade) into the grades.txt file
    elif int(selection) == 3:
        with open(r'D:\javaProject 1\data\grades.txt','a') as grades:

            student_id = get_student_id()
            number_of_subjects = validate_integer_input("Please enter the number of subjects enrolled by the student: ")
            count = 0
            subject_score = []

            #allow user to enter the subject details for a specific number of times specified
            while number_of_subjects > count:

                course_name = validate_string_input("Please enter the course name: ")
                marks = validate_float_input("Please enter student's score: ")

                if marks >= 90:
                    letter_grade = "A*"
                elif marks >= 80:
                    letter_grade = "A"
                elif marks >= 70:
                    letter_grade = "B"
                elif marks >= 60:
                    letter_grade = "C"
                elif marks >= 50:
                    letter_grade = "D"
                elif marks < 50:
                    letter_grade = "F"

                count+=1
                subject_score.append((course_name, marks, letter_grade))

            grades.write( "\n" + str(student_id) + " , " + str(subject_score)[1:-1])

    #read and print the student's academic performance specified by the user with student ID
    elif int(selection) == 4:
        with open(r'D:\javaProject 1\data\grades.txt','r') as grades:
            header = grades.readline()
            records = grades.readlines()
        
            student_id = get_student_id()
            found = False

            #loop through the records of students' academic detail and check if the specified student ID is in the record 
            for record in records:
                if record.startswith(str(student_id)):
                    with open(r'D:\javaProject 1\data\students.txt','r') as students_detail:
                        header = students_detail.readline()
                        records = students_detail.readlines()

                        #loop through the students profile records and check if the specified student ID exists
                        for student_profile in records:
                            if student_profile.startswith(str(student_id)):
                                print(f"Student Profile: {student_profile.strip()}")
                                print(f"Academic Performance: {record[10:].strip()}")
                                found = True

            #inform user if the specified student ID is not in the records
            if not found:
                print("No record found for this student id")
    
    #show students' peformance of a specific subject with average, highest and lowest marks.
    elif int(selection) == 5:
        with open(r'D:\javaProject 1\data\courses.txt','r') as courses:
            header = courses.readline()
            records = courses.readlines()

            course_name = validate_string_input("Please enter the course name: ")
            found = False

            #loop through the courses recorded in the courses.txt and look for the course ID for the course specified by the user
            for record in records:
                record = record.strip().split(",")
                if course_name.strip().lower() == record[1].strip().lower():
                    found = True
                    course_id = record[0]
                    
                    print(f"                             Course ID: {course_id}  Course Name: {course_name}")
                    print("____________________________________________________________________________________________")
                    with open(r'D:\javaProject 1\data\grades.txt','r') as grades:
                        header = grades.readline()
                        grade_records = grades.readlines()

                        score_list = []
                        record_list = []
                        total_score = 0
                        accumulator = 0
                        
                        #loop through the grade details of student recorded in grades.txt file
                        for record in grade_records:
                            record = record.strip()  
                            
                            #separate the student id from the records
                            parts = record.split(', (')
                            student_id = parts[0].strip()
                            course_parts = parts[1:]
                            
                            #process each courses
                            for course_info in course_parts:
                                course_info = course_info.strip()
                                if course_info.endswith(')'):
                                    course_info = course_info[:-1]
                                elif course_info.endswith('),'):
                                    course_info = course_info[:-2]
                                
                                #split course data
                                course_data = []

                                parts = course_info.split(",")

                                #clean the data extracted by removing those unnecesary symbols
                                for item in parts:
                                    cleaned_data = item.strip().strip("'")
                                    course_data.append(cleaned_data)
                                
                                #check if each students' grade record consist of course name, score and letter grade
                                if len(course_data) == 3:
                                    course, score, letter_grade = course_data
                                    score = float(score)

                                    #check if the subject matches the entered course name
                                    if course.strip().lower() == course_name.strip().lower():
                                        record_list.append((student_id, score, letter_grade))
                                        score_list.append(score)
                                        total_score += score
                                        accumulator += 1

                        #display results
                        counter = 0
                        score_list.sort()
                        for record in record_list:
                            counter += 1
                            print(f"{counter}. {record}")
                        print(f"Average Score: {total_score/accumulator:.2f}")
                        print(f"Highest Score: {score_list[-1]}")
                        print(f"Lowest Score: {score_list[0]}")

            #inform user if the course does not exist in the courses.txt file
            if not found:
                print(f"No record found for this course: {course_name}")

    elif int(selection) == 6:
        pass
    
    #halt the program
    elif int(selection) == 7:
        break
    
    #Prompt the user for a valid selection
    else:
        print("Please enter a valid selection.")
        continue





