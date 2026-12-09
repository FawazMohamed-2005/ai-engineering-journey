def display_employees(employees):
    for index, employee in enumerate(employees, start=1):
        print(f"{index}. {employee['name']} | {employee['department']} | {employee['salary']}")
def filter_department(employees,department):
  result=filter(lambda x:x['department']==department,employees)
  return list(result)
def highest_paid(employees):
  result=max(employees,key=lambda x:x['salary'],default=None)
  return result
def sort_employees(employees):
  result=sorted(employees,key=lambda x:(-x['salary'],x['age']),reverse=True)
  return result
def average_salary(employees):
   return sum(emp['salary'] for emp in employees)/len(employees)
def department_totals(employees):
    totals = {}

    for employee in employees:
        department = employee["department"]
        salary = employee["salary"]

        totals[department] = totals.get(department, 0) + salary

    return totals
def salary_report(employees):
   def salary_report(employees):
    return {
        employee["name"]: employee["salary"] * 12
        for employee in employees
    }
def department_count(employees):
   dept={}
   for emp in employees:
      dept[emp['department']]=dept.get(emp['department'],0)+1
   
   return dept

def increment_report(employees):
   return {
      employee["name"]:employee["salary"]+employee['salary']*0.1 for employee in employees
   }

def high_salary_employees(employees,threshold):
   for employee in employees:
      if employee['salary']>=threshold:
         yield {employee['name']:employee['salary']}
def generate_report(employees):
    for emp in employees:
        yield f"{emp['name']} | {emp['department']} | Annual Salary: {emp['salary'] * 12}"