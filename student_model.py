# from pydantic import BaseModel ,model_validator
# class student(BaseModel):
#     name:str
#     age:int
#     marks:float

# s=student(name='Tejas',age='21',marks=40.5)
# s_1=(student.model_validate(s))

# print(s_1)
# a=s.model_dump({"name","age"})
# print(a)


# from pydantic import BaseModel

# class Student(BaseModel):
#     name: str
#     age: int
#     marks: float

# s = Student(name="Tejas", age="21", marks=40.5)

# s_1 = Student.model_validate(s)

# print(s.model_dump_json(indent=2))

# Include only name and age

# from pydantic import BaseModel

# class Student(BaseModel):
#     name: str
#     age: int
#     marks: float

# s = Student(name="Tejas", age="21", marks=40.5)

# s_1 = Student.model_validate(s)

# print(s_1)

# # Include only name and age

# from pydantic import BaseModel

# class Student(BaseModel):
#     name: str
#     age: int
#     marks: float

# s = Student(name="Tejas", age="21", marks=40.5)

# s_1 = Student.model_validate(s)

# print(s_1)

# # Include only name and age
# a = s.model_dump(include={"name", "age"})

# print(a)


from pydantic import BaseModel,Field

class Patients(BaseModel):
        name:str
        age:int=Field(strict=True)
        weight:float

def insert_patient_data(ab:Patients):
            print(ab.name)
            print(ab.age)
            print(ab.weight)
            print('inserted')
# def update_patient_data(ab:Patients):
#             print(ab.name)
#             print(ab.age)
#             print('updated data')

patient_info={'name':'amar','age':20,'weight':'10'}

patient1=Patients(**patient_info)  
insert_patient_data(patient1)