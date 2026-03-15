from access_control import CONTROL_NUM, compute_access_level, validate_access, audit_log

@audit_log
def authorize():
    access_level = compute_access_level(CONTROL_NUM)
    if validate_access(access_level):
        return "ACCESS GRANTED"
    else:
        return "ACCESS DENIED"

if __name__ == "__main__":
    decision = authorize()
    print("Final Authorization Decision:", decision)

from media_engine import CONTROL_NUM, FAVORITE_ARTIST, process_stream

# Compute stream limit
stream_limit = CONTROL_NUM + len(FAVORITE_ARTIST)

# Process the stream
total_plays, records_processed = process_stream(stream_limit)

# Display summary
print("\n--- Streaming Analytics Summary ---")
print(f"CONTROL_NUM Used: {CONTROL_NUM}")
print(f"FAVORITE_ARTIST Used: {FAVORITE_ARTIST}")
print(f"Computed Stream Limit: {stream_limit}")
print(f"Total Plays: {total_plays}")
print(f"Number of Records Processed: {records_processed}")