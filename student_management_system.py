
import json

class Student:

    def __init__(self, student_id, name, age, marks):

        self.student_id = student_id
        self.name = name
        self.age = age
        self.marks = marks

        self.total = sum(marks)
        self.percentage = self.total / 3
        self.grade = self.calculate_grade()

    def calculate_grade(self):

        if self.percentage >= 90:
            return "A+"
        elif self.percentage >= 80:
            return "A"
        elif self.percentage >= 70:
            return "B"
        elif self.percentage >= 60:
            return "C"
        elif self.percentage >= 50:
            return "D"
        else:
            return "Fail"

    def display(self):

        print("\nStudent ID:", self.student_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("English:", self.marks[0])
        print("Math:", self.marks[1])
        print("Computer:", self.marks[2])
        print("Total:", self.total)
        print("Percentage:", round(self.percentage, 2))
        print("Grade:", self.grade)

    def to_dict(self):

        return {
            "Name": self.name,
            "Age": self.age,
            "Marks": self.marks,
            "Total": self.total,
            "Percentage": self.percentage,
            "Grade": self.grade
        }


class StudentManagementSystem:

    def __init__(self):

        self.__students = {}
        self.filename = "students.json"

    def add_student(self):

        try:

            student_id = input("Enter Student ID: ").strip()

            if not student_id:
                raise ValueError("Student ID cannot be empty.")

            if student_id in self.__students:
                raise ValueError("Student ID already exists.")

            name = input("Enter Student Name: ").strip()

            if not name:
                raise ValueError("Name cannot be empty.")

            age = int(input("Enter Student Age: "))

            if age <= 0:
                raise ValueError("Age must be greater than zero.")

            print("\nEnter Marks of Three Subjects")

            marks = []

            for subject in ["English", "Math", "Computer"]:

                mark = float(input("Enter " + subject + " Marks: "))

                if mark < 0 or mark > 100:
                    raise ValueError("Marks must be between 0 and 100.")

                marks.append(mark)

            student = Student(student_id, name, age, marks)

            self.__students[student_id] = student

            print("\nStudent Added Successfully!")

        except ValueError as e:
            print("Input Error:", e)

        except Exception as e:
            print("Unexpected Error:", e)

        else:
            print("Student record stored in memory.")

        finally:
            print("Add Student Operation Completed.")

    def display_students(self):

        try:

            if not self.__students:
                raise LookupError("No student records found.")

            print("\n========== STUDENT RECORDS ==========")

            for student in self.__students.values():
                student.display()

        except LookupError as e:
            print("Display Error:", e)

        finally:
            print("Display Operation Completed.")

    def search_student(self):

        try:

            student_id = input("Enter Student ID to Search: ").strip()

            if student_id not in self.__students:
                raise KeyError("Student record not found.")

            print("\nStudent Found Successfully!")

            self.__students[student_id].display()

        except KeyError as e:
            print("Search Error:", e)

        finally:
            print("Search Operation Completed.")

    def delete_student(self):

        try:

            student_id = input("Enter Student ID to Delete: ").strip()

            if student_id not in self.__students:
                raise KeyError("Student ID does not exist.")

            del self.__students[student_id]

            print("Student Deleted Successfully!")

        except KeyError as e:
            print("Delete Error:", e)

        finally:
            print("Delete Operation Completed.")

    def save_records(self):

        try:

            records = {}

            for student_id, student in self.__students.items():

                records[student_id] = student.to_dict()

            with open(self.filename, "w") as file:

                json.dump(records, file, indent=4)

            print("Records Saved Successfully!")

        except PermissionError:
            print("Error: Permission denied.")

        except OSError as e:
            print("File Error:", e)

        finally:
            print("Save Operation Completed.")

    def read_records(self):

        try:

            with open(self.filename, "r") as file:

                records = json.load(file)

                if not records:
                    print("File is empty.")

                else:

                    print("\n========== SAVED RECORDS ==========")

                    for student_id, details in records.items():

                        print("\nStudent ID:", student_id)

                        for key, value in details.items():

                            print(key, ":", value)

        except FileNotFoundError:
            print("Error: Student file does not exist.")

        except json.JSONDecodeError:
            print("Error: File contains invalid JSON.")

        except PermissionError:
            print("Error: Permission denied.")

        finally:
            print("Read File Operation Completed.")

    def load_records(self):

        try:

            with open(self.filename, "r") as file:

                records = json.load(file)

                for student_id, details in records.items():

                    student = Student(
                        student_id,
                        details["Name"],
                        details["Age"],
                        details["Marks"]
                    )

                    self.__students[student_id] = student

            print("Previous Records Loaded Successfully!")

        except FileNotFoundError:
            print("No previous records found.")

        except (json.JSONDecodeError, KeyError, TypeError, ValueError) as e:
            print("Loading Error:", e)

        finally:
            print("Load Operation Completed.")

    def menu(self):

        self.load_records()

        while True:

            print("\n================================")
            print("     STUDENT MANAGEMENT SYSTEM")
            print("================================")

            print("1. Add Student")
            print("2. Display All Students")
            print("3. Search Student")
            print("4. Delete Student")
            print("5. Save Records")
            print("6. Read Saved Records")
            print("7. Exit")

            try:

                choice = int(input("\nEnter Your Choice: "))

                if choice == 1:
                    self.add_student()

                elif choice == 2:
                    self.display_students()

                elif choice == 3:
                    self.search_student()

                elif choice == 4:
                    self.delete_student()

                elif choice == 5:
                    self.save_records()

                elif choice == 6:
                    self.read_records()

                elif choice == 7:

                    self.save_records()

                    print("\nThank You for Using Student Management System!")

                    break

                else:
                    print("Invalid Choice! Select between 1 and 7.")

            except ValueError:
                print("Input Error: Please enter a valid menu number.")

            except Exception as e:
                print("Unexpected Error:", e)

            finally:
                print("\nMain Menu Operation Completed.")


obj = StudentManagementSystem()

obj.menu()
