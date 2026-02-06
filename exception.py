# exception handling
# a=input("input")
# print(int(a*a))
# print("hi")
#except is only executed when error in try block
# try:
#  a=int(input("enter a number: "))
#  for i in range(1,11):
#     print(f"{a}*{i}={a*i}")
# except Exception as e:
#     print(e)
# except Exception:
#      print('custom error')
# except ValueError as v:
#   print(v)
# print("hi")
# print("bye")  
# try:
#     num=int(input('enter a index: '))
#     a=[2,78,90]
#     print(a[num])
# except ValueError:
#     print("not integer")
# except IndexError as i:
#     print(i)    
# except Exception as e:
#     print(e)    
#using exception covers all errors but index and value errors are used to tell user very specific errors rather than vague errors. exception is used as a safety net to catch unknown errors and is also checked last
# try:
    # num=int(input('enter a index: '))
    # a=[2,78,90]
    # print(a[num])   
# except Exception as e:
#     print(e)    
# finally:
#     print('always executed')
# finally is essential if the program crashes because of unexpected error or if the try/except block is in a function and return is in the try/except block then the block below is skipped. to ensure the required code runs finally block is used.
# def check_number():
#     try:
#         return "Task Successful"
#     finally:
#         print("I will run even though the function returned!")

#     print("I will NEVER run.") # This is skipped because of the return
# raising custom errors
# a=int(input('enter a value: '))
# if(a<5 or a>9):
#     raise ValueError('fail')
# class custom_error(Exception):
#     pass

# try:
#     num = int(input('enter a index: '))
#     a = [2, 78, 90]
    
#     if num == 999: # Let's say 999 is your special "custom" fail case
#         raise custom_error
        
#     print(a[num])

# except custom_error:
#     print("This is my special CUSTOM error!")
# except IndexError:
#     print("That index doesn't exist in the list.")
# except ValueError:
#     print("That's not even a number!")
# except Exception as e:
#     print(f"Something else went wrong: {e}")
# bare except not recommended cause it can hide bugs
# when num==999 it goes from raise to the except custom_error block
# exception is recommended in class block as it covers all cases but for eg:using value error(parent) catches custom_error(treats it as a value_error),value error(family member),index_error(no,not a part of family),except Exception(yes,grandparent of all errors). 
# so it follows a tree structure