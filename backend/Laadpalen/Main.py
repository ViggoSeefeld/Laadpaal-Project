import time
#from Laadpalen_Init import run_init
from Updates import run_updates

if __name__ == "__main__":
    # Run initialization once
    #run_init()
    
    # Run updates constantly
    while True:
        run_updates()
        time.sleep(1)  # Small delay to prevent excessive CPU usage
