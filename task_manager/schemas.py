from pydantic import BaseModel, Field, field_validator
from typing import Literal, Optional


##################################### Task Create ############################################
class TaskCreate(BaseModel):
    title: str = Field(min_length=3, max_length=50)
    priority:Literal["low", "medium", "high"]
    description:str = "No description"

    @field_validator("title")
    @classmethod
    def checkFirstLetterUpperCase(cls,value):
        if value and value[0].isupper():
             return value
        else:
             raise ValueError("First letter in the title of the task must be in upper case.")

##################### Uncomment the next line for the required demonstration of this class ##################

# task1 = TaskCreate(title = "Mytask1", priority = "low", description = "Task description") # passing the
#                                                                                           # 3 arguments properly
# print(task1)
#
# print("Serialization as a dict.")
# print(task1.model_dump()) # dumping the model as a dictionary
# print("Serialization as a JSON object")
# print(task1.model_dump_json()) # dumping the model as a JSON
#
# task2 = TaskCreate(title = "Mytask2",  priority = "high" ) # uses the default value of the description
#
# print(task2)
#
# task3 = TaskCreate(title="mytask", priority="other", description = 111) # raises the title's first letter upper case error, and
#                                                      #  priority with invalid value error
#                                                       # and description with non-string

################################## Task Update #######################################

class TaskUpdate(BaseModel):
    title: Optional[str] = Field(default= None, min_length=3, max_length=50)
    priority: Optional[Literal["low", "medium", "high"]] = None
    description:Optional[str] = None
    @field_validator("title")
    @classmethod
    def checkFirstLetterUpperCase(cls,value):
        if value and value[0].isupper():
             return value
        else:
             raise ValueError("First letter in the title of the task must be in upper case.")

##################### Uncomment the next line for the required demonstration of this class ##################

# updatetask1 = TaskUpdate() # update task with no arguments
# print(updatetask1)
# updatetask2 = TaskUpdate(title = "Mytask1", priority = "low", description = "update description") # passing all arguments properly
# print(updatetask2)
# updatetask3 = TaskUpdate(title="updatedTitle", priority = "other", description =111)  # passing title argument with lower case
#                                                                     #,priority with an invalid value
#                                                                     # and description with non-string

##################################### Task Response #########################################

class TaskResponse(BaseModel):
    task_id:int
    title: Optional[str] = Field(default= None, min_length=3, max_length=50)
    priority: Literal["low", "medium", "high"]
    description: str
    status:Literal["Pending", "running", "done"]
    @field_validator("title")
    @classmethod
    def checkFirstLetterUpperCase(cls,value):
        if value and value[0].isupper():
             return value
        else:
             raise ValueError("First letter in the title of the task must be in upper case.")









