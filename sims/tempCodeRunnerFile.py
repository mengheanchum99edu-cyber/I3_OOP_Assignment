from utils.exceptions import *

try:
    raise NotFoundError("Student S0009 not found")
except SIMSError as e:
    print("caught: ", e.message)
print(isinstance(ValidationError("x" ), SIMSError))