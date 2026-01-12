# Import IOError module
from os import strerror

# Handle errors
class StudentsDataException(Exception):
    pass

class BadLine(StudentsDataException):
    def __init__(self, line):
        super().__init__(f"Bad line: {line}")

class FileEmpty(StudentsDataException):
    def __init__(self, filename):
        super().__init__(f"File is empty: {filename}")


# Asks the user for the file's name
file_name = input("Enter the file's name: ")

# Reads the file contents and counts the sum of the received points for each student
student_points = {}

try:
    with open(file_name, "r") as file:
        # Read all lines from the file at once
        students = file.readlines()

        # Check if the file is empty
        if not students:
            raise FileEmpty(file_name)

        # Validate file content
        for line in students:
            text = line.split()
            if len(text) != 3:
                raise BadLine(line) 
            
            # Process each line
            name, surname, points = text

            # Convert points to float
            try:
                points = float(points)
            except ValueError:
                raise BadLine(line)
            
            # Generate full name key
            full_name = f"{name} {surname}"    

            # Sum points for each student
            student_points[full_name] = student_points.get(full_name, 0) + points
    
    # Print the results sorted by student names
    for student in sorted(student_points.keys()):
        print(f"{student}: {student_points[student]}") 

except IOError as e:
    if e.errno is not None:
        print("IOError: ", strerror(e.errno))
except StudentsDataException as e:
    print(e)