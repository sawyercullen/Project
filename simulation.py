
import random

MIN_CUSTOMERS = 10          
MAX_CUSTOMERS = 40          
CUSTOMERS_PER_GUIDE = 6     
TRIALS = 1000               


def simulate_day(guides):
    """Simulate one rafting day and return customers we cannot accommodate."""

    customers = random.randint(MIN_CUSTOMERS, MAX_CUSTOMERS)

    capacity = guides * CUSTOMERS_PER_GUIDE

    if customers > capacity:
        unserved = customers - capacity
    else:
        unserved = 0

    return unserved

def average_unserved(guides, trials):
    """Simulate many days and calculate average unserved customers."""

    total = 0

    for trial in range(trials):
        total = total + simulate_day(guides)

    return total / trials


def run_simulation():
    """Compare guide staffing options and recommend the best choice."""

    options = [2, 3, 4, 5, 6]
    results = []

    print("\nRunning rafting business simulation...")
    print("Simulating", TRIALS, "days for each staffing level.\n")

    print("Guides     Average Unserved Customers")

    for guides in options:
        average = average_unserved(guides, TRIALS)
        results.append(average)

        print(guides, "         ", round(average, 2))

    recommended = 0

    for i in range(len(options)):
        if results[i] < 1 and recommended == 0:
            recommended = options[i]

    if recommended == 0:
        print("\nNo staffing option met the goal.")
        print("Consider testing more guides.")

    else:
        print("\nRecommendation: Schedule", recommended, "guides per day.")
        print("This is the fewest guides averaging fewer than")
        print("1 unserved customer per day.")
