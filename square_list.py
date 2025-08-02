# Author: Cullen Rance
# GitHub username: CRanc351
# Date: 08-01-2025
# Description: Squares the given numbers in the list.

def square_list(numbers):
  """
  Replaces each number in some list with squared values.

  This function modifies or "mutates" the list.

  Args:
    A list of numbers.
  """
  #length command gives us length of list, range gets the sequence of all numbers in the original list. For loop then just
  # executes the command over each value in the list.
  for i in range(len(numbers)):
    numbers[i] = numbers[i] ** 2
    #The numbers part where we square each value is then where we mutate each entry in the list. The for loop
    # Just repeatedly applies the same action to every single item in the list.. Modifying it.