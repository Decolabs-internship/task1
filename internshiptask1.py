#create a list to store user input
my_lists = []
#loop through five times
while True:
    #ask user to add task
    add_list = input("Enter your task to add: ")
    #add task to the list
    my_lists.append(add_list)

    #enumerate the list
    for e,lists in enumerate(my_lists):
        print(f"{e+1}.{lists}")
