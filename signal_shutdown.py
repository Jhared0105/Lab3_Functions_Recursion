CONTROL_NUM = 3
FAVORITE_ARTIST = "21 savage"

def audit_log(func):
    """Decorator to log start and completion of shutdown."""
    def wrapper(*args, **kwargs):
        print("Authorization Started")
        result = func(*args, **kwargs)
        print("Authorization Completed")
        return result
    return wrapper

def _recursive_shutdown(power):
    """Recursive function without decorator."""
    print(f"Current signal strength: {power}")
    if power == 0:
        return 1
    else:
        return 1 + _recursive_shutdown(power - 1)

@audit_log
def signal_shutdown(power):
    """Decorated entry point for shutdown."""
    return _recursive_shutdown(power)

# Initialize power
power = CONTROL_NUM + len(FAVORITE_ARTIST)  # 3 + 8 = 11

# Run recursive shutdown
total_calls = signal_shutdown(power)
print("Total Recursive Calls:", total_calls)