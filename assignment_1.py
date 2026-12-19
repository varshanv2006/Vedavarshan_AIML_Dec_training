def check_username(str_1):
    if len(str_1) <5:
        return False
    if str_1.strip() == "":
        return False
    if str_1.lower() == "admin":
        return False
    return True
Str_1=input("user_name:")

is_valid = check_username(Str_1)
if is_valid:
    print("valid")
else:
    print("invalid")







