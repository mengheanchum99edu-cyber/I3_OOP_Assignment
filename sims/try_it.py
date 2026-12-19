# from utils.exceptions import *

# try:
#     raise NotFoundError("Student S0009 not found")
# except SIMSError as e:
#     print("caught: ", e.message)
# print(isinstance(ValidationError("x" ), SIMSError))




# from utils.constants import *
# print(PASS_SCORE, SCORE_WEIGHTS, GRADE_SCALE[0])


from utils.validators import Validator as V

print(V.validate_name("    Sok  Dara     "))

for  bad in ("", "A", "Jonh3", "@@@", None, 42):
    try :
        V.validate_name(bad)
    except Exception as e:
        print(repr(bad), "->", type.__name__, e)
