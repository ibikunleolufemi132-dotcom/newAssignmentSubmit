def pyquiz():
 print("^^^^^^^^^^^^^^^^^^ Welcome to python quiz game !! ^^^^^^^^^^^^^^^^^^^^^^^^^^^")
 print('NOTE: if your spelling is incorrect then it is considered as wrong answer')
 score = 0
 question_no = 0
 playing = input('Do you want to play ?(yes/no) \n').lower()
 if playing == 'yes' or playing == 'y':
     question_no += 1

# ------1
     print("(a): central processing unit\n(b): cpu processing unit\n(c): cyber protecting unit\n(d): cybertron autobots unite\n(a, b, c or d)")
     ques = input(f'\n{question_no}. what does CPU stand for? ').lower()
     if ques == 'a':
         score +=1
         print('correct! you got 1 point\n')
         
     else:
         print('Incorrect!')
         print(f'current answer is -->(a) central processing unit')  

# ------2
     question_no += 1
     print("(a): graphics processing unit\n(b): gpu processing unit\n(c): graphite protecting unit\n(d): grabertron autobots unite (a, b, c or d)")
     ques = input(f'\n{question_no}. what does GPU stand for? ').lower()
    
     if ques =='a':
         score +=1
         print('correct! you got 1 point\n')
        
     else:
         print('Incorrect!')
         print(f'current answer is -->(a) graphics processing unit')

# -----3
     question_no += 1
     print("(a): random access memory\n(b): ram ametre memos\n(c): raspberry and mayo's\n(d): renita and memory\n(a, b, c or d)")
     ques = input(f'\n{question_no}. what does RAM stand for? ').lower()
    
     if ques == 'a':
         score +=1
         print('correct! you got 1 point\n')
        
     else:
         print('Incorrect!')
         print(f'current answer is -->(a) random access memory')

# -----4
     print("(a): central proessing unit\n(b): cpu processing unit\n(c): power supply unit\n(d): cybertron autobots unite (a, b, c or d)")
     question_no += 1
     ques = input(f'\n{question_no}. what does PSU stand for? ').lower()
    
     if ques == 'c':
         score +=1
         print('correct! you got 1 point\n')
        
     else:
         print('Incorrect!')
         print(f'current answer is -->(c) power supply unit')


# -----5
     print("(a): random access memory\n(b): ram ametre memos\n(c): raspberry and mayo's\n(d): read only memory\n(a, b, c or d)")
     question_no += 1
     ques = input(f'\n{question_no}. what does ROM stand for? ').lower()
    
     if ques == 'd':
         score +=1
         print('correct! you got 1 point\n')
         
     else:
         print('Incorrect!')
         print(f'current answer is --> read only memory')


# ------6 


 else:
     print('Thank you you are out of a game.')
     quit()

 print(f'\nnumber of question is {question_no}')
 print(f'your score is {score}')
 try:
    percentage = (score *100)/question_no
 except:
     print('0% quetions are correct') 

 print(f'{percentage}% questions are correct.')
pyquiz()