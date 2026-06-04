
class Company:
    def __init__(self):
      self.employees = []

    def add_employee(self,employee):
       
        self.employees.append(employee)

    def remove_employee(self):
         employee = input("Enter Empoloyee Name : ")
         for employ in self.employees:
            if employee == employ.employe_name:
               print(f"{employ.employe_name} removed ")
               self.employees.remove(employ)
            
            else:
                print("Employee is not from this company")
        

    def search_employee(self ):
        employee_id = int(input("Enter The ID : "))
       
        found = False
        for employee in self.employees:
            if employee_id == employee.employe_id:
                found = True
                print(f"{employee_id} Matched ")
                employee.display_info()


        if found == False:
            print(f"{employee_id} Not Found! ")
    

    def show_all_employee(self):
        for employee in self.employees:
            employee.display_info()

    def save_to_file(self):
        with open("file handleing","a") as f:
             for employee in self.employees:
                  f.write(f"{employee.employe_name},{employee.employe_id},{employee.salary},\n")
             


    def load_from_file(self):
            employee_id = int(input("Enter The ID : "))
            with open("file handleing","r") as f:
            
             for data in f:
                info =  data.split(",")
                x = int(info[1])
                if x == employee_id:
                    print("id found 👍")
                    print(info[0],info[1],info[2])
                    break
             else:
                print(f"{employee_id} id not found 👎")
          
       
class Employee:
    def __init__(self,employe_name,employe_id,salary):
        self.employe_name = employe_name
        self.employe_id = employe_id
        self.salary = salary

    def display_info(self):
        print(f"name = {self.employe_name}\nid = {self.employe_id}\nsalary =  {self.salary}" )
        



# employee1 = Employee(input("Enter Empoloyee name : "),int(input("Enter your id : ")),int(input("Enter the Salary : ")))


company = Company()
    
is_running = True
while is_running:
     print("""               1. Add Employee
               2. Remove Employee
               3. Search Employee
               4. Show All Employee
               5. Save Employee
               6. Load Employee
               7. Exit   """)
     choice = int(input("Enter Your Choice (1,2,3,4,5,6,7) : "))
     if choice == 1:
          employee1 = Employee(input("Enter Empoloyee name : "),int(input("Enter your id : ")),int(input("Enter the Salary : ")))
          company.add_employee(employee1)
     elif choice == 2:
                company.remove_employee()
     elif choice == 3:
                company.search_employee()
     elif choice == 4:
                company.show_all_employee()
     elif choice == 5:
                company.save_to_file()
     elif choice == 6:
                company.load_from_file()
     elif choice == 7:
                break





# employee1 = Employee("Pranjal Raj",101,200000)

# employee2 = Employee("Elon Musk",102,20000)


# company = Company()

# # company.add_employee(employee1)
# # company.add_employee(employee2)

# # company.search_employee(101)
# # company.search_employee(102)
# # company.save_to_file(employee2)
# # company.save_to_file(employee1)
# # company.remove_employee(employee1)
# # company.show_all_employee()
# company.load_from_file(102)
# company.load_from_file(105)
       