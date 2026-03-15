CONTROL_NUM = 3
FAVORITE_ARTIST = "21 savage"

def compute_access_level(control):
    return control + len(FAVORITE_ARTIST)

def validate_access(level):
    threshold = CONTROL_NUM * 5
    return level >= threshold

def audit_log(func):
    def wrapper(*args, **kwargs):
        print("Authorization Started")
        result = func(*args, **kwargs)
        print("Authorization Completed")
        return result
    return wrapper