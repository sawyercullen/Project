# Montana River Adventures

Montana River Adventures is a Python program designed to manage rafting reservations and recorded rafting trips. The program allows users to add and update reservations, record completed trips, view trip history, and analyze rafting business data through reports and charts.

# Menu Options

1. View reservations
2. Add or update reservation
3. Record a rafting trip
4. View trip history
5. Revenue report
6. View charts
7. Run rafting staffing simulation
8. Save and exit

# Files

- `final_project2.py` - Main program containing the menu and program functions.
- `reservations.csv` - Stores customer reservation information.
- `trips.csv` - Stores recorded rafting trips.
- `people_by_river.png` - Bar chart showing the number of people rafting on each river.
- `people_by_date.png` - Line chart showing the number of people rafting on different dates.
- `README.md` - Project description and documentation.

# Reports

The revenue report summarizes recorded rafting trips and displays:

- Total number of trips
- Total number of people rafting
- Average group size
- Most popular river
- Total trips and people by river

# Charts

![People on Rafting Trips by River](people_by_river.png)

This chart compares the number of people rafting on each river and helps identify which rivers are attracting the most customers.

![People on Rafting Trips by Date](people_by_date.png)

This chart shows the number of people rafting on different dates and helps identify busier days for the business.


# Simulation

**Business Question:** How many rafting guides should Montana River Adventures schedule each day?

**How it works:** The simulation randomly generates between 10 and 40 customers per day. Each guide can accommodate up to 6 customers. The program simulates 1,000 days for each staffing level and measures the average number of customers who cannot be accommodated.

**Staffing Options Tested:** 2, 3, 4, 5, and 6 guides.

**Results:**

| Guides | Average Unserved Customers |
|---|---|
| 2 | 13.32 |
| 3 | 8.23 |
| 4 | 4.39 |
| 5 | 1.67 |
| 6 | 0.32 |

**Chart:**

![Rafting Guide Staffing Simulation](simulation_results.png)

**Recommendation:** Schedule 6 guides per day. Six guides are the only staffing option that averages fewer than one unserved customer per day.

**Trade-off:** Scheduling more guides increases staffing costs. However, having enough guides allows the business to accommodate more customers and avoid turning away potential business.

**Assumption:** Every guide can accommodate exactly 6 customers per day, and customer demand is randomly distributed between 10 and 40. Actual demand and guide capacity may vary depending on river conditions, trip length, and customer experience.
