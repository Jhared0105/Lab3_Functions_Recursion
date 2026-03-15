CONTROL_NUM = 3
FAVORITE_ARTIST = "21 savage"

def monitor(func):
    """Decorator to log processing start and end."""
    def wrapper(*args, **kwargs):
        print("Processing Started")
        result = func(*args, **kwargs)
        print("Processing Completed")
        return result
    return wrapper

def play_count_stream(limit):
    """Generator yielding squared even numbers up to the limit."""
    for i in range(2, limit + 1, 2):
        yield i * i

@monitor
def process_stream(limit):
    """Aggregates total plays and counts records processed."""
    total_plays = 0
    record_count = 0
    for play_count in play_count_stream(limit):
        print(f"Generated Play Count: {play_count}")
        total_plays += play_count
        record_count += 1
    return total_plays, record_count