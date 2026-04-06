from argon2 import PasswordHasher
ph = PasswordHasher()


"""User Registeration"""
def register():
  users={}

  # Retrieving the existing users from the file
  try:
    with open("users.txt", "r") as file:
      users = {line.strip().split(":")[0]: line.strip().split(":")[1] for line in file}
  except FileNotFoundError:
    users={}

  username=input("Enter your username: ")

  # Checking for uniqueness of the username
  if username in users:
    print("Username already exists!")
    return

  # Hashing the password
  password=input("Enter your password: ")
  hashed_password = ph.hash(password)

  users[username]=hashed_password

  # Storing the user details in the file
  with open("users.txt", "a") as f:
    f.write(f"{username}:{hashed_password}\n")

  print("Registration successful!")



"""User Login"""
def login():
  username=input("Enter your username: ")
  password=input("Enter your password: ")

  users={}

  # Retrieving the existing users from the file
  try:
    with open("users.txt","r") as file:
      users={line.strip().split(":")[0]:line.strip().split(":")[1] for line in file}
  except FileNotFoundError:
    users={}
    print("No users stored") # Prints the message if there are no registered users
    return None, False

  # Verifying the User
  if username in users:
    try:
      stored_password=users[username]
      ph.verify(stored_password, password)
      print("Login Successful!")
      return username,True
    except:
      print("Login Unsuccessful! Try again!")
      return username,False



"""Adding Task"""
def add_task(username):
    task = input("Enter the task description: ")

    # Storing the tasks in the file created for the Logged-In User
    with open(f'tasks_{username}.txt', 'a') as file:
        task_id = sum(1 for line in open(f'tasks_{username}.txt')) + 1
        file.write(f"{task_id},{task},Pending\n")

    print("Task added successfully.")



"""Viewing Tasks"""
def view_tasks(username):
    print("My Tasks")

    # Viewing the tasks of the Logged-In User
    with open(f'tasks_{username}.txt', 'r') as file:
        for line in file:
            task_id, task_desc, status = line.strip().split(",")
            print(f"ID: {task_id}, Task: {task_desc}, Status: {status}")




"""Updating Tasks"""
def update_task(username):
    task_id = input("Enter the task ID to mark as completed: ")
    tasks = []
    flag=0

    # Updating the status of the task by task ID
    with open(f'tasks_{username}.txt', 'r') as file:
        for line in file:
            task_id_in_file, task, status = line.strip().split(',')
            if task_id_in_file == task_id:
                status = "Completed"
                flag=1
            tasks.append(f"{task_id_in_file},{task},{status}")

    # Checking whether the task ID is valid or not
    if flag==1:
      with open(f'tasks_{username}.txt', 'w') as file:
          for task in tasks:
              file.write(task + '\n')
      print("Task marked as completed.")
    else:
      print("Invalid Task ID")



"""Deleting Task"""
def delete_task(username):
    task_id = input("Enter the task ID to be deleted: ")
    tasks=[]
    flag=0

    # Deleting the task by task ID
    with open(f'tasks_{username}.txt', 'r') as file:
          for line in file:
              task_id_in_file, task, status = line.strip().split(',')
              if task_id_in_file == task_id:
                  flag=1
                  continue
              tasks.append(f"{task_id_in_file},{task},{status}")

    # Checking whether the task ID is valid or not
    if flag==1:
      with open(f'tasks_{username}.txt', 'w') as file:
          for task in tasks:
              file.write(task + '\n')
      print("Task has been deleted.")
    else:
      print("Invalid Task ID")




"""Main Menu and Task Menu"""
def task_menu(username):

    while True:
        print("\n--- Task Menu ---")
        print("1. Add a Task")
        print("2. View Tasks")
        print("3. Mark a Task as Completed")
        print("4. Delete a Task")
        print("5. Logout")

        choice = input("Enter your choice (1–5): ")

        if choice == '1':
            add_task(username)
        elif choice == '2':
            view_tasks(username)
        elif choice == '3':
            update_task(username)
        elif choice == '4':
            delete_task(username)
        elif choice == '5':
            print("Logging out...")
            break
        else:
            print("Invalid choice. Please try again.")



def main():

    while True:
        print("\n=== Welcome to Task Manager ===")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Choose an option (1–3): ")

        if choice == '1':
            register()
        elif choice == '2':
            username,login_status=login()
            if login_status:
                task_menu(username)
        elif choice == '3':
            print("Exiting the Application!")
            break
        else:
            print("Invalid input. Please try again.")


if __name__ == "__main__":
    main()


    

