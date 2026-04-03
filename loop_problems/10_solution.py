# impelment an exponential backoff strtegy that double the wait time between retries
# starting from 1 Second, but stops after 5 retires

import time

wait_time = 1
max_retries = 3
attempts = 0


while attempts < max_retries:
    print("Attempt", attempts + 1, "-wait time", wait_time)
    time.sleep(wait_time)
    wait_time *= 2
    attempts += 1
    
    
    
    
        