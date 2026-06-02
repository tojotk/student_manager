# entry point to the application
print('hi_world')

def  main():    
    # to collect and save student details
    student = []
    status = True
    while status:
         print('=====MENU=====')
         print('1. Add Student')
         print('2. Add Scholarship Student')
         print('3. View all Student')
         print('4. Exit')
        
         user_choice = input("Enter your choice : ")


         if(user_choice == '1'):
             ## methods to add 
                print('1. Student added successfully')
         elif(user_choice == '2'):
             ## methods to add Scholarship student
                print('2. Scholarship Student added successfully')

         elif(user_choice == '3'):
             ## display entries in 'students'
               print('**********')

         elif(user_choice == '4'):
             status = False
             break      # used to break loop
         else :
                print('Please select a valid choice')
    


# initialize python project

if __name__ == '__main__':
    main()