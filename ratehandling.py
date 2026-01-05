import time

# Dictionary to store request timestamps per user
requests = {}

# Rate limit settings
LIMIT = 5          # max requests
TIME_WINDOW = 60   # time window in seconds

def is_allowed(user_id):
    current_time = time.time()

    # Initialize user entry if not present
    if user_id not in requests:
        requests[user_id] = []

    # Remove timestamps older than TIME_WINDOW
    requests[user_id] = [
        t for t in requests[user_id]
        if current_time - t < TIME_WINDOW
    ]

    # Check if user is within limit
    if len(requests[user_id]) < LIMIT:
        requests[user_id].append(current_time)
        return True
    else:
        return False


# ------------------ DEMO / TEST ------------------
if __name__ == "__main__":
    user = "user_1"

    print("Sending 7 requests...\n")
    for i in range(7):
        if is_allowed(user):
            print(f"Request {i+1}: Allowed")
        else:
            print(f"Request {i+1}: Blocked (Rate limit exceeded)")
        time.sleep(1)