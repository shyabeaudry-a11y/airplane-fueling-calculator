#******************************************************************************
# Author:           Shya Beaudry
# Assignment:       Assignment 04
# Date:             11/29/2026
# Description:      A menu dirven airplane fueling calculator that collects and validates
#                   aircraft information, inlcuding tail numbers, mavimum tank capacites,
#                   and current fuel quantites.
#                   The program stores aircraft records in parallel lists, calculates the 
#                   fuel needed for each tank, and displays aircfraft information in a 
#                   formateed table. Upon exiting, the prgram displays the total number of
#                   aircraft entered, total gallons required, and average gallons required
#                   per aircraft. 
# Revisions:        A01.1 - Built a basic calculator. Slightly changed the 
#                   wording of theinput and output sentence's for clarity.
#                   A02.1 - Restructured the code to use functions and a main() execution.
#                   A02.2 - Set variable's in the main() function to their correct values.
#                   A03.1 - Added a menu system that allows the user to enter multiple
#                   or just quit the program. Added input validation for each get function
#                   that print's error messages. Added printed totals for total number of 
#                   planes served and total amount of gallons pumped when quit is selected.
#                   A03.2 - Removed the while True and break in the main() function and 
#                   replaced with a variable controlled while loop and an if statement.
#                   Docstrings were also added to each function to clarify their purposes.
#                   A04.1 -  Modified the program to store user input in parallel lists.
#                   Added a third menu option that allows the user to display all entered plane
#                   information in a table. Added functions to process the lists and calculate
#                   the total and average gallons pumped. Updated the docstrings to include 
#                   parameters, return values, and their data types.
#                   A04.2 - Updated program documentation and corrected table formatting for
#                   portfolio use.
#******************************************************************************

ADD_PLANE = 1
PRINT_LIST = 2
QUIT = 3

def main():
  """Runs the airplane fueling calculator
  :param: none
  :return: none""" 
  tail_number_list = []
  max_capacity_list = []
  left_current_list = []
  right_current_list = []
  left_needed = 0.0
  right_needed = 0.0
  menu_choice = 0
  total_planes_fueled = 0
  total_gallons_pumped = 0.0
  average_gallons_pumped = 0.0
  i = 0

  print_introduction()

  print_menu()
  menu_choice = get_menu_choice()

  while menu_choice != QUIT:
    if menu_choice == ADD_PLANE:

      i = len(tail_number_list)

      tail_number_list.append(get_tail_number())
      max_capacity_list.append(get_max_capacity())
      left_current_list.append(get_left_current(max_capacity_list[i]))
      right_current_list.append(get_right_current(max_capacity_list[i]))

      left_needed = calc_left_needed(max_capacity_list[i],
                              left_current_list[i])
      right_needed = calc_right_needed(max_capacity_list[i],
                               right_current_list[i])

      print_gallons_needed(tail_number_list[i], left_needed,right_needed)
  
    elif menu_choice == PRINT_LIST:
      print_plane_list(tail_number_list, max_capacity_list, left_current_list, 
                      right_current_list)

    print_menu()
    menu_choice = get_menu_choice()

  if len(tail_number_list) == 0:
    print("\nNo planes were entered.")
  else:
    total_planes_fueled = len(tail_number_list)
    total_gallons_pumped = calc_total_gallons_pumped(max_capacity_list,
                                                     left_current_list,
                                                     right_current_list)
    average_gallons_pumped = calc_average_gallons_pumped(total_gallons_pumped,
                                                         total_planes_fueled)
    print_totals(total_planes_fueled, total_gallons_pumped, 
                 average_gallons_pumped)

  print_goodbye()

def print_introduction():
  """Displays the welcome message
  :param: none
  :return: none"""
  print ("Welcome to the Airplane Fueling Calculator!")

def print_menu():
  """Displays the menu options
  :param: none
  :return: none"""
  print("\n1. Add plane")
  print("2. Print plane list")
  print("3. Quit")

def get_menu_choice():
  """Gets and validates the user's menu choice
  :param: none
  :return: menu_choice, int"""
  menu_choice = input("\nEnter a menu choice: ")

  while not menu_choice.isdigit() or (menu_choice != "1" and 
                                      menu_choice != "2" and 
                                      menu_choice != "3"):
    print("Invalid menu choice. Enter 1, 2, or 3.")
    menu_choice = input("\nEnter a menu choice: ")

  menu_choice = int(menu_choice)
  return menu_choice

def get_tail_number():
  """Gets and validates the planes tail number
  :param: none
  :return: tail_number, str"""
  tail_number = " "
  tail_number = (input("\nEnter the tail number of the plane: "))
  tail_number = tail_number.upper()

  while (not tail_number.startswith("N") or 
        len(tail_number) < 2 or
        len(tail_number) > 6 or
        "I" in tail_number or
        "O" in tail_number or 
        tail_number[1] == "0"):

      if not tail_number.startswith("N"):
        print("Invalid tail number. Must start with N.")
      elif len(tail_number) < 2:
        print("Invalid tail number. Must have at least 2 characters.")
      elif len(tail_number) > 6:
        print("Invalid tail number. Cannot exceed 6 characters.")
      elif "I" in tail_number or "O" in tail_number:
        print("Invalid tail number. Cannot contain I or O.")
      elif tail_number[1] == "0":
        print("Invalid tail number. First character after N cannot be 0.")

      tail_number = (input("\nEnter the tail number of the plane: "))
      tail_number = tail_number.upper()

  return tail_number

def get_max_capacity():
  """Gets and validates the maximum wing tank capacity
  :param: none
  :return: max_capacity, int"""
  max_capacity = input("Enter the maximum capacity per wing tank: ")

  while not max_capacity.isdigit() or int(max_capacity) <= 0:
    print("Invalid maximum capacity. Enter a positive whole number.")
    max_capacity = input("Enter the maximum capacity per wing tank: ")

  max_capacity = int(max_capacity)
  return max_capacity

def get_left_current(max_capacity):
  """Gets and validates the current fuel in the left tank
  :param: max_capacity, int
  :return: left_current, float"""
  left_current = float(input("Enter the current gallons in left wing tank: "))

  while left_current < 0 or left_current > max_capacity:
      print("Invalid entry. Enter a number between 0 and the maximum capacity.")
      left_current = float(input("Enter the current gallons in left wing tank: "))
  
  return left_current

def get_right_current(max_capacity):
  """Gets and validates the current fuel in the right tank
  :param: max_capacity, int
  :return: right_current, float"""
  right_current = float(input("Enter the current gallons in right wing tank: "))

  while right_current < 0 or right_current > max_capacity: 
      print("Invalid entry. Enter a number between 0 and the maximum capacity.")
      right_current = float(input("Enter the current gallons in right wing tank: "))
  
  return right_current

def calc_left_needed(max_capacity, left_current):
  """Calculates the fuel needed for the left tank
  :param: max_capacity, int; left_current, float
  :return: left_needed, float"""
  left_needed = 0.0
  left_needed = max_capacity - left_current
  return left_needed

def calc_right_needed(max_capacity, right_current):
  """Calculates the fuel needed for the right tank
  :param: max_capacity, int; right_current, float
  :return: right_needed, float"""
  right_needed = 0.0
  right_needed = max_capacity - right_current
  return right_needed

def print_gallons_needed(tail_number, left_needed, right_needed):
  """Displays the gallons needed for each wing tank
  :param: tail_number, str; left_needed, float; right_needed, float
  :return: none"""
  print(f"\n{tail_number} needs {left_needed:.1f} gallons for the left tank and "
  f"{right_needed:.1f} gallons for the right tank to reach maximum capacity.")

def print_plane_list(tail_number_list, max_capacity_list, left_current_list, 
                     right_current_list):
  """Displays a table of all the lists
  :param: tail_number_list, list of str; max_capacity_list, list of int; 
          left_current_list, list of float; right_current_list, list of float
  :return: none"""
  i = 0
  left_needed = 0.0
  right_needed = 0.0
  if len(tail_number_list) == 0:
    print("\nNo planes have been entered.")
  else:
    print(f"\n{'Tail-Number':<12} {'Max Capacity':<14} {'Left Current':<14} "
          f"{'Right Current':<14} {'Left Needed':<12} {'Right Needed':<12}")
    print(f"{'-' * 12} {'-' * 14} {'-' * 14} {'-' * 14} {'-' * 12} {'-' * 12}")
  while i < len(tail_number_list):
    left_needed = calc_left_needed(max_capacity_list[i], left_current_list[i])
    right_needed = calc_right_needed(max_capacity_list[i], 
                                     right_current_list[i])
    print(f"{tail_number_list[i]:<12} {max_capacity_list[i]:<14} "
          f"{left_current_list[i]:<14.1f} {right_current_list[i]:<14.1f} "
          f"{left_needed:<12.1f} {right_needed:<12.1f}")
    i += 1

def calc_total_gallons_pumped(max_capacity_list, left_current_list,
                              right_current_list):
  """Calculates total gallons pumped
  :param: max_capacity_list, list of int; left_current_list, list of float; 
          right_current_list, list of float
  :return: total_gallons_pumped, float"""
  i = 0
  total_gallons_pumped = 0.0
  left_needed = 0.0
  right_needed = 0.0
  while i < len(max_capacity_list):
    left_needed = calc_left_needed(max_capacity_list[i], left_current_list[i])
    right_needed = calc_right_needed(max_capacity_list[i], 
                                     right_current_list[i])
    total_gallons_pumped = (total_gallons_pumped + left_needed + right_needed)
    i += 1
  return total_gallons_pumped
 
def calc_average_gallons_pumped(total_gallons_pumped, total_planes_fueled):
  """Calculates the average gallons pumped per plane
  :param: total_gallons_pumped, float; total_planes_fueled, int
  :return: average, float"""
  average = total_gallons_pumped / total_planes_fueled
  return average

def print_totals(total_planes_fueled, total_gallons_pumped, average_gallons_pumped):
  """Displays the total planes fueled, total gallons pumped, 
  and average gallons pumped
  :param: total_planes_fueled, int; total_gallons_pumped, float
          average_gallons_pumped, float
  :return: none"""
  print(f"\nYou fueled {total_planes_fueled} plane(s) and pumped " 
        f"a total of {total_gallons_pumped:.1f} gallons of Avgas!")
  print(f"The average gallons pumped per plane was "
        f"{average_gallons_pumped:.1f} gallons of Avgas!")

def print_goodbye():
  """Displays the goodbye message
  :param: none
  :return: none"""
  print("\nHave a safe flight!")

main()
