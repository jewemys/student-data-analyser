students = [
    "Jeremy,gmail.com,72",
    "Alice,yahoo.com,85",
    "David,gmail.com,61",
    "Sarah,outlook.com,90",
    "Tom,gmail.com,58",
    "Jake,yahoo.com,77"
]

# Some test data for my functions

def parse_students(students):
    output = [] # This should contain the parsed contents
    
    splitter = [student.split(",") for student in students]
    # ["name"] should contain name
    # ["domain"] should contain domain
    # ["grade"] should contain grade
    
    for item in splitter:
        info = {
                    "name": "",
                    "domain": "",
                    "grade" : 0     # Assuming every student will have a grade
                } # For each item we will create their own mini dictionary that will append to output

        info["name"] = item[0].capitalize()
        info["domain"] = item[1]
        info["grade"] = int(item[2])
        
        output.append(info) # Give our dictionary to the output list
        
    return output

def calculate_average(students):
    grades = [] # start with a empty list to collect all grades individually
    
    parsed_students = parse_students(students)
    
    for item in parsed_students:
        grades.append(int(item["grade"]))
        
    avg = sum(grades) / len(grades)
    
    return round(avg, 1)

def find_highest_students(students):
    output = []
    grade_scores = []
    highest_grade = 0
    
    parsed_students = parse_students(students)
    
    for item in parsed_students:
        grade_scores.append(int(item["grade"])) # Add all the scores to a list
        
    highest_grade = max(grade_scores) # grabs the highest score
    
    for item in parsed_students:        
        if int(item["grade"]) == highest_grade:
            output.append(item)
    return output

def find_lowest_students(students):
    output = []
    grade_scores = []
    
    parsed_students = parse_students(students)
    
    for item in parsed_students:
        grade_scores.append(int(item["grade"])) # Add all the scores to a list
        
    lowest_grade = min(grade_scores) # grabs the lowest score
    
    for item in parsed_students:        
        if int(item["grade"]) == lowest_grade:
            output.append(item)
    return output

def count_domains(students):
    output = {}
    
    parsed_students = parse_students(students)
    
    for item in parsed_students:
        if item["domain"] in output:
            output[item["domain"]] += 1
        else:
            output[item["domain"]] = 1
    
    return output

def average_grade_by_domain(students):
    output = {}
    
    parsed_students = parse_students(students)
    
    for item in parsed_students:
        if item["domain"] in output:
            output[item["domain"]].append(item["grade"])
        else:
            output[item["domain"]] = [item["grade"]] # should create a list
            
    
    for domain, grade in output.items():
        output[domain] = round(sum(grade) / len(grade), 1)
    
    return output

def grade_bands(students):
    bands = {
        "First": [],
        "2:1": [],
        "2:2": [],
        "Fail": []
    }
    
    parsed_students = parse_students(students)
    
    for item in parsed_students:
        
        if item["grade"] >= 70:
            bands["First"].append(item)
        elif item["grade"] >= 60:
            bands["2:1"].append(item)
        elif item["grade"] >= 50:
            bands["2:2"].append(item)
        else:
            bands["Fail"].append(item)
            
    return bands

print(find_highest_students(students))
print(find_lowest_students(students))
print(calculate_average(students))
print(count_domains(students))
print(average_grade_by_domain(students))
print(grade_bands(students))