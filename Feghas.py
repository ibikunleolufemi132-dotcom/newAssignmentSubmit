letters = ("a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z","@",".","+","A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z")
numbers = [1,2,3,4,5,6,7,8,9,0,"/"]
courses = ("[1]Frontend Development \n[2]Data Analysis \n[3]Backend Development \n[4]UI/UX Design \n[5]Python Programming")
expertise = (
 "\n[1]Beginner\n"
 "[2]Intermediate\n"
 "[3]Advanced"
 )
frontend_roadmap = """
Frontend Development Roadmap
Select the topics you’re most interested in:

HTML & CSS

Learn to structure and style web pages.
Comprehensive

JavaScript Basics

Understand basic programming with JavaScript.
Comprehensive

React.js

Build interactive UIs with React.
Comprehensive

Responsive Design

Ensure your websites look great on all devices.
Comprehensive"""

data_analysis_roadmap = """
Data Analysis Roadmap
Select the topics you’re most interested in:

Excel Basics

Introduction to Excel formulas, formatting, and layouts.
Comprehensive

Data Cleaning

Clean and organize raw data into usable formats.
Comprehensive

Pivot Tables & Charts

Summarize and visualize data effectively.
Comprehensive

Basic Dashboarding

Create interactive Excel dashboards.
Comprehensive"""

backend_development_roadmap = """
Data Analysis Roadmap
Select the topics you’re most interested in:

Excel Basics

Introduction to Excel formulas, formatting, and layouts.
Comprehensive

Data Cleaning

Clean and organize raw data into usable formats.
Comprehensive

Pivot Tables & Charts

Summarize and visualize data effectively.
Comprehensive

Basic Dashboarding

Create interactive Excel dashboards.

Comprehensive"""
Design_roadmap = """
UI/UX Design Roadmap
Select the topics you’re most interested in:

Design Principles

Understand core design fundamentals.
Comprehensive

Figma

Use Figma to create modern UI designs.
Comprehensive

Wireframes

Plan app layouts and user flows.
Comprehensive

Prototyping

Create interactive design mockups.
Comprehensive"""
pythonProgrammingRoadmap = """
Python Programming Roadmap
Select the topics you’re most interested in:

Python Basics

Introduction to Python syntax and logic.
Comprehensive

Data Structures

Learn about lists, tuples, dictionaries, etc.
Comprehensive

OOP

Object-oriented programming in Python.
Comprehensive

Django/Flask

Build web apps with Python frameworks.
Comprehensive"""
input1 = tuple(input("What is your favorite food: "))
tuple = ()
tuple.__add__(input1)
print(tuple)
availableSessions = ("[1]February/2026\n""[2]June/2026\n""[3]September/2026")
previous_tech_knowledge = ("yes","no")
surname = []
name = []
date_of_birth = []
gender = []
whatsapp_or_phoneNumber = []
email = []
course_preference = []
expertise_level = []
previous_tech_knowledge_answer = []
session = []
modeOfLearning = []
classSchedule = []
heardAboutUs = []

def personal_info():
 print("\nstep1/3")
 print("********** FEGHAS ACADEMY REGISTRATION ****************")
 print("***** [1] PERSONAL INFO: lets get to know you; ******** \n")
 print ("Personal information: \nLets get to know a few details to help us personalize your journey....\n")
 def inputOne():
  input1 = list(input("Enter your surname: ").upper())
  surname.append(input1)
 inputOne()

 def inputTwo():
  input2 = list(input("Enter other names: ").upper())
  name.append(input2)
 inputTwo()

 def inputThree():
  input3 = list(input("Enter date of birth [dd/mm/yyyy]: ")) 
  date_of_birth.append(input3)
 inputThree()

 def inputFour():
  input4 = list(input("Enter gender or sex [male/female]: ").lower())
  gender.append(input4)
 inputFour()

 def inputFive():
  input5 = list(input("Enter whatsapp number/phone number: "))
  whatsapp_or_phoneNumber.append(input5)
 inputFive()

 def inputSix():
  input6 = list(input("Enter Email Address: "))
  email.append(input6)
 inputSix()

def course_content():
  print("\nstep2/3")
  print("******* COURSE SELECTION: choose your path; ***********\n")
  print("Course content: \nChoose your tech path: Select the program tha aligns with your passion and goals")

  print(f"********** [2] SELECT A COURSE ***************** \nThe available courses are:\n{courses}")
  def inputSeven():
   input7 = (input("Enter course preference: "))
   #input7(course_preference)
   if input7 == "1":
    print(f"{frontend_roadmap}")
   elif input7 == "2":
    print(f"{data_analysis_roadmap}")
   elif input7 == "3":
    print(f"{backend_development_roadmap}")
   elif input7 == "4":
    print(f"{Design_roadmap}")
   elif input7 == "5": 
    print(f"{pythonProgrammingRoadmap}")
   else:
    print("Invalid input")
    input7 = list(input7)
    course_preference.append(input7 )
  inputSeven()
  def inputEight():
   input8 = list(input(f"Enter level of expertise{expertise}: ").upper())
   input8.append(expertise_level)
  inputEight()
  def inputNine(): 
   input9 = list(input("Any previous knowledge in tech(yes/no): ").lower())
   input9.append(previous_tech_knowledge_answer)
   print("\n")
  inputNine

def mode_of_learning():
 print("\nstep3/3")
 print(f"********* SESSION & LEARNING PREFERENCES ********")
 print(f"Fine-Tune Your Learning Experience \nPick your session, mode fo learning, and lets make it official...")
 print(f"\n\n")

 input10 = list(input(f"Select a session from the following:\n {availableSessions}\n"))
 input11 = list(input(f"Select a mode of learning: \n(a)Online\n(b)Onsite: \n"))
 input12 = list(input(f"Class schedule \n(a)Weekdays \n(b)Weekends"))
 input13 = list(input(f"How did you hear about us?\n "))
 session.append(input10)
 modeOfLearning.append(input11)
 classSchedule.append(input12)
 heardAboutUs.append(input13)


def review_and_submit():
 print("Thanks for your patience")
 print("CHECK YOUR EMAIL FOR DETAILED INFORMATION")
 print("Reveiws and information: check them out!")
 print("REVIEWS")
 print(f"Full Name:{surname} {name}\nEmail: {email}\nCourse: {course_preference}")
 if course_preference == "1":
  print(f"Roadmap:\n {frontend_roadmap}")
 if course_preference == "2":
  print(f"Roadmap:\n {data_analysis_roadmap}")
 if course_preference == "3":
  print(f"Roadmap:\n {backend_development_roadmap}")
 if course_preference == "4":
  print(f"Roadmap:\n {Design_roadmap}")
 if course_preference == "5":
  print(f"Roadmap:\n {pythonProgrammingRoadmap}")
 print(f"Session: {session}\nMode of learning: {modeOfLearning}")
 print(f"Class Schedule: {classSchedule} -classes\nHeard About Us From:{heardAboutUs}")
 input14 = (input(f"(s to submit, b to go back)"))
 if input14 == "s":
  print("\nTHANK YOU VERY MUCH!!!;  \nSuccess you are now a student of Feghas Innovation Academy... \nPLEASE CHECK YOUR EMAIL AFTER 12hours TO SHOW DETAILS OF MEANS OF PAYMENT")
 elif input14 == "b":
  mode_of_learning()
 else:
  print("Invalid input")


