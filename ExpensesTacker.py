# Pseudo-Code
# addExpense function()
#     print "Enter date of expense:"
#     scan input_date
#     validate input_date
#     print "Enter description of expense:"
#     scan input_description
#     print "Enter category of expense:"
#     scan input_category
#     print "Enter amount spent:"
#     scan input_amount
#     validate input_amount
#     open CSV file in append mode
#     write input_date, input_description, input_category, input_amount to CSV file
#     close CSV file
#     return confirmation message

# main function()
#     loop until user chooses to exit:
#         print "Menu:"
#         print "1. Add Expense"
#         print "2. Exit"
#         scan user_choice
#         if user_choice is 1:
#             call addExpense()
#         elif user_choice is 2:
#             exit program
#         else:
#             print "Invalid option, try again"

import csv
import os
import time
from datetime import datetime

def addExpense():
    #Validate date
    while True:
        date_input = input("Enter date of expense (YYYY-MM-DD): ") 
        try:
            date = datetime.strptime(date_input, "%Y-%m-%d").date() #Will compare user input with datetime format, saving its data if sucessfull
            break
        except ValueError:
            print("Invalid date format! Please use YYYY-MM-DD.\n") #Will throw an exception in case format inserted by user does not match datetime
       
    description= input("Enter description of expense: ")
    category= input("Enter category of expense: ")
    
    while True:
        try:
            amount = float(input("Enter amount spent: "))
            if amount <= 0:
                print("Amount must be greater than 0.\n")
            else:
                break
        except ValueError:
            print("Invalid amount! Please enter a number.\n")
            
    
    with open("expenses.csv", mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date,description,category,amount])

    print("The expense was added successfully!\n")


def deleteExpense():
    
    import curses

    def curses_delete(stdscr):
        

        curses.curs_set(0) #Hide cursor
    
        with open("expenses.csv", mode="r", newline="") as file:
            reader= list(csv.reader(file))
         
        if not reader:
            stdscr.addstr(0,0,"No expenses to delete!")
            stdscr.getch()
            return
            
        current_row = 0
        
        while True:
            stdscr.clear()
            stdscr.addstr(0, 0, "Select an expense to delete (Enter to delete, q to cancel):\n")

            for idx, row in enumerate(reader):
                arrow = "-> " if idx == current_row else "   "
                stdscr.addstr(idx + 1, 0, f"{arrow}{row}")

            key = stdscr.getch()

            if key == curses.KEY_UP and current_row > 0:
                current_row -= 1
            elif key == curses.KEY_DOWN and current_row < len(reader) - 1:
                current_row += 1
            elif key == ord("\n"):  # Enter key
                reader.pop(current_row)
                with open("expenses.csv", mode="w", newline="") as file:
                    writer = csv.writer(file)
                    writer.writerows(reader)
                stdscr.addstr(len(reader) + 2, 0, "Expense deleted! Press any key to continue.")
                stdscr.getch()
                break
            elif key == ord("q"):
                break

            stdscr.refresh()

    curses.wrapper(curses_delete)


        

def main():
    while True:
        os.system("cls")
        print("Menu")
        print("1. Add Expense")
        print("2. Delete Expense")
        print("3. Exit")
        choice=input("Choose an option: ")

        if choice == "1":
            addExpense()
        elif choice == "2":
            deleteExpense()
        elif choice == "3":
            print("Exiting programm...")
            break
        else:
            print("Invalid option, try again.\n")

if __name__== "__main__":
    main()



