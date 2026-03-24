"""
****************************************************************************
Additional info
 1. I declare that my work contins no examples of misconduct, such as
 plagiarism, or collusion.
 2. Any code taken from other sources is referenced within my code solution.
 3. Student ID: W2181746
 4. Date: 2025.11.10
****************************************************************************

"""
from graphics import *
import csv
import math

data_list = []   # data_list An empty list to load and hold data from csv file

#Dictionary for Airline Codes (Table 02)

AIRPORTS = {
    "LHR": "London Heathrow",
    "MAD": "Madrid Adolfo Suárez-Barajas",
    "CDG": "Charles De Gaulle International",
    "IST": "Istanbul Airport International",
    "AMS": "Amsterdam Schiphol",
    "LIS": "Lisbon Portela",
    "FRA": "Frankfurt Main",
    "FCO": "Rome Fiumicino",
    "MUC": "Munich International",
    "BCN": "Barcelona International"
}
 
# Dictionary of Airline Codes (Table 3)

AIRLINES = {
    "BA": "British Airways",
    "AF": "Air France",
    "AY": "Finnair",
    "KL": "KLM",
    "SK": "Scandinavian Airlines",
    "TP": "TAP Air Portugal",
    "TK": "Turkish Airlines",
    "W6": "Wizz Air",
    "U2": "easyJet",
    "FR": "Ryanair",
    "A3": "Aegean Airlines",
    "SN": "Brussels Airlines",
    "EK": "Emirates",
    "QR": "Qatar Airways",
    "IB": "Iberia",
    "LH": "Lufthansa"
}




def load_csv(CSV_chosen):
    """
    This function loads any csv file by name (set by the variable 'selected_data_file') into the list "data_list"
    YOU DO NOT NEED TO CHANGE THIS BLOCK OF CODE
    """
    with open(CSV_chosen, 'r') as file:
        csvreader = csv.reader(file)
        header = next(csvreader)  #skips the header row 
        for row in csvreader:
            data_list.append(row) # Append each row on csv file to the data_list



#************************************************************************************************************

'''
***************    Task A    ***************
'''


#Validating the inputs

def get_valid_airport_code(): 
    
    '''
    Prompt to get a valid 3 letter Apirport Code (Case Sensitive) 
    Returns the validated uppercase airport code
    '''
    #prints the available airport names
    '''
    print("\nAvailable Airport Codes:")
    for code, name in AIRPORTS_NAMES.items():
        print(f"{code} - {name}")
    print()
    '''

    while True :
        airport_code = input("Enter the three-letter code for the departure city required: ").upper()
        if len(airport_code) != 3:
            print("Wrong code length - please enter a three-letter city code")
            continue
        if airport_code not in AIRPORTS :
            print("Unavailable city code - please enter a valid city code")
            continue
        return airport_code
def get_valid_year():
    """
    Prompt for get valid 4-digit year (2000-2025).
    Returns the validated year as a sring.
    """

    while True :
        year_input = input("Enter the year required in the format YYYY: ")

        # Check if input is 4 digits
        if not year_input.isdigit() or len(year_input) != 4:
            print("Wrong data type - please enter a four-digit year value")
            continue
        year = int(year_input)
        
        # Check the year range

        if year < 2000 or year > 2025:
           print("Out of range - please enter a value from 2000 to 2025")
           continue
        return year
    
def load_airport_data():
    """
    Handles file selection, loading, and displays confirmation.
    Returns tuple of (filename, airport_name, year).
    """
    # Clear any existing data
    data_list.clear()

    while True :
    # Get validated inputs
        airport_code = get_valid_airport_code()
        year = get_valid_year()
    
    # Create filename
    
        filename = f"{airport_code}{year}.csv"
    
    # Load the CSV file while checking weather file is available or not
        try:
            load_csv(filename)
            break
        except FileNotFoundError:
            print(f"Error: The file '{filename}' was not found.")
            continue
    # Get full airport name
    airport_name = AIRPORTS[airport_code]
    
    # Display confirmation
    print("*" * 72)
    print(f"File {filename} selected - Planes departing {airport_name} {year}.")
    print("*" * 72)
    
    return filename, airport_name, year

#************************************************************************************************************

'''
***************    Task B    ***************
'''


def analyze_flight_data():
    """
    Calculates all required outcomes from the data_list.
    Returns a dictionary with all calculated values.
    """
    results = {}
    
    # 1. Total number of flights
    results['total_flights'] = len(data_list)
    
    # 2. Flights from Terminal 2
    results['terminal_2_flights'] = sum(1 for row in data_list if len(row) > 8 and row[8].strip() == "2")

    # 3. Flights under 600 miles

    under_600_count = 0
    for row in data_list:
        distance = int(row[5])
        if distance < 600:
            under_600_count += 1
    results['under_600_miles'] = under_600_count

    # 4. Air France Airways Airways flights
    airfrance_airways_flights = sum(1 for row in data_list if row[1].startswith("AF"))
    results['air_france_count'] = sum(1 for row in data_list if len(row) > 1 and row[1].startswith("AF"))
    
    # 5. Flights departing in temperatures below 15C
    below_count = 0
    for row in data_list:
        temp_str = row[10].split("°")[0]
        clean_temp = ''.join(ch for ch in temp_str if ch.isdigit() or ch == '-')
        temperature = int(clean_temp) if clean_temp else 0
        if temperature < 15:
            below_count += 1
    results['below_15_temp'] = below_count

    # 6. Average number of British Airways departures per hour (rounded to two decimal places)
    ba_flights = [row for row in data_list if row[1].startswith("BA")]
    total_ba = len(ba_flights)
    avg_ba_per_hour = total_ba/12
    results['avg_ba_per_hour'] = round(avg_ba_per_hour, 2)
    
    # 7. percentage of total departures that are British Airways aircraft (rounded to two decimal places
    total = len(data_list)
    perecent_ba = (total_ba/total) * 100 if total > 0 else 0
    results['perecent_ba'] = round(perecent_ba, 2) 
    
    # 8. percentage of Air France flights with a delayed departure (rounded to two decimal places)
    af_delayed_count = 0
    for row in data_list:
        airline_code = row[1][0:2]
        if airline_code == 'AF':
            if row[2] != row[3]:  
                af_delayed_count += 1

    if airfrance_airways_flights > 0:
        delayed_percentage = round((af_delayed_count / airfrance_airways_flights) * 100, 2)
    else:
        delayed_percentage = 0

    results['af_delayed_percentage'] = delayed_percentage
    
    # 9. Hours of rain (unique hours where rain occurred)
    rain_hours = set()
    for row in data_list:
        if "rain" in row[10].lower():
            hour = row[2].split(":")[0]  # Extract hour from time
            rain_hours.add(hour)
    results['rain_hours'] = len(rain_hours)

    # 10. full name of the least common destination (or names if more than one)
    destination_counts = {}
    for row in data_list:
        dest_code = row[4]
        destination_counts[dest_code] = destination_counts.get(dest_code, 0) + 1

    # Find the minimum destinations 
    min_count = min(destination_counts.values())

    # Find all airport codes with this minimum destination count
    least_common_codes = [code for code, count in destination_counts.items() if count == min_count]

    # Convert codes to full airport names using the dictionary
    least_common_destinations = [AIRPORTS.get(code, "Unknown Airport") for code in least_common_codes]

    results['least_common_destinations'] = least_common_destinations
    
    return results


#************************************************************************************************************

'''
***************    Task C    ***************
'''


def display_results(results, filename, airport_name, year):
    """
    Displays formatted results to the console.
    """
    print()
    print("*" * 85)
    print(f"File {filename} selected - Planes departing {airport_name} {year}")
    print("*" * 85)
    print(f"The total number of flights from this airport was {results['total_flights']}")
    print(f"The total number of flights departing from Terminal 2 {results['terminal_2_flights']}")
    print(f"The total number of departures of flights that are under 600 miles was {results['under_600_miles']}")
    print(f"There were {results['air_france_count']} Air France aircrafts departed from this airport")
    print(f"There were {results['below_15_temp']} flights from this airport departing in temperatures below 15 Celcius")
    print(f"There was an average of {results['avg_ba_per_hour']} British Airways flights per hour from this airport")
    print(f"British Airways aircraft made up {results['perecent_ba']}% of all departures")
    print(f"{results['af_delayed_percentage']}% of Air France flights were delayed")
    print(f"There were {results['rain_hours']} hours in which rain fell")

    if len(results['least_common_destinations']) == 1:
        print(f"The least common destination is {results['least_common_destinations']}")
    else:
        print(f"The least common destinations are {results['least_common_destinations']}")


def save_results_to_file(results, filename, airport_name, year):
    """
    Saves results to results.txt file, appending to existing content.
    """
    with open("results.txt", "a", encoding='utf-8') as file:
        file.write("\n" + "*" * 85 + "\n")
        file.write(f"File {filename} selected - Planes departing {airport_name} {year}\n")
        file.write("*" * 85 + "\n")
        file.write(f"The total number of flights from this airport was {results['total_flights']}\n")
        file.write(f"The total number of flights departing from Terminal 2 {results['terminal_2_flights']}\n")
        file.write(f"The total number of departures of flights that are under 600 miles was {results['under_600_miles']}\n")
        file.write(f"There were {results['air_france_count']} Air France aircrafts departed from this airport\n")
        file.write(f"There were {results['below_15_temp']} flights from this airport departing in temperatures below 15 Celcius\n")
        file.write(f"There was an average of {results['avg_ba_per_hour']} flights per hour from this airport\n")
        file.write(f"British Airways aircraft made up {results['perecent_ba']}% of all departures\n")
        file.write(f"{results['af_delayed_percentage']}% of Air France flights were delayed\n")
        file.write(f"There were {results['rain_hours']} hours in which rain fell\n")
        
        if len(results['least_common_destinations']) == 1:
            file.write(f"The least common destination is {results['least_common_destinations']} \n")
        else:
            file.write(f"The least common destinations are {results['least_common_destinations']} \n")
        
        file.write("\n")
  
    

def get_valid_airline_code():
    """
    Prompts user for valid 2-character airline code with validation.
    Handles case conversion and validates against available airlines.
    Returns uppercase airline code.
    """
    while True:
        airline_code = input("Enter a two-character Airline code to plot a histogram: ").strip().upper()
        
        if airline_code in AIRLINES:
            return airline_code
        else:
            print("Unavailable Airline code please try again.")




'''
***************    Task D    ***************
'''


def create_histogram(airline_code, airport_name, year):
    """
    Displays number of flights per hour for a selected airline.
    """

    # Count flights per hour (0–11)
    hourly_counts = [0] * 12
    for row in data_list:
        if row[1].startswith(airline_code):
            hour = int(row[2].split(":")[0])
            if 0 <= hour < 12:
                hourly_counts[hour] += 1

    # Window setup
    airline_name = AIRLINES[airline_code]
    win = GraphWin(f"{airline_name} Departures", 800, 600)
    win.setBackground("white")

    # Graph dimensions 
    max_flights = max(hourly_counts) if max(hourly_counts) > 0 else 1
    graph_height = 470
    graph_width = 600
    x_start = 150
    y_start = 60
    bar_height = graph_height / 12
    scale = graph_width / max_flights


    # Drawing Axis

    y_axis = Line(Point(x_start, y_start),
                  Point(x_start, y_start + graph_height))
    y_axis.setWidth(2)
    y_axis.draw(win)

    x_axis = Line(Point(x_start, y_start + graph_height),
                  Point(x_start + graph_width, y_start + graph_height))
    x_axis.setWidth(2)
    x_axis.draw(win)


    # Horizontal Bars

    for hour in range(12):
        count = hourly_counts[hour]
        bar_len = count * scale

        y_top = y_start + hour * bar_height + 3
        y_bottom = y_start + (hour + 1) * bar_height - 3

        bar = Rectangle(Point(x_start, y_top),
                        Point(x_start + bar_len, y_bottom))
        bar.setFill("pink")
        bar.setOutline("black")
        bar.setWidth(2)
        bar.draw(win)

        # Draw count label at end of bar
        if count > 0:
            label = Text(Point(x_start + bar_len + 15,
                               (y_top + y_bottom) / 2),
                         str(count))
            label.setSize(10)
            label.setStyle("bold")
            label.draw(win)

        # Hour label on left
        hour_label = Text(Point(x_start - 30,
                                (y_top + y_bottom) / 2),
                          str(hour))
        hour_label.setSize(10)
        hour_label.draw(win)


    # Title and Axis label

    title = Text(Point(400, 30), f"Departures by hour for {airline_name} \n from {airport_name} {year}")
    title.setSize(16)
    title.setStyle("bold")
    title.draw(win)

    x_label = Text(Point(x_start + graph_width / 2,
                         y_start + graph_height + 20),
                   "Number of Flights")
    x_label.setSize(12)
    x_label.draw(win)

    y_label = Text(Point(x_start - 90,
                         y_start + graph_height / 2),
                   "Hours")
    y_label2 = Text(Point(x_start - 90,
                         y_start + 40 + graph_height / 2),
                   "00:00")
    y_label3 = Text(Point(x_start - 90,
                         y_start + 60 + graph_height / 2),
                   "to")
    y_label4 = Text(Point(x_start - 90,
                         y_start + 80 + graph_height / 2),
                   "12:00")
    
    y_label.setSize(12)
    y_label.draw(win)

    y_label2.setSize(12)
    y_label2.draw(win)

    y_label3.setSize(12)
    y_label3.draw(win)

    y_label4.setSize(12)
    y_label4.draw(win)
    
    click_to_close = Text(Point(400, 580), "click to close")
    click_to_close.setSize(10)
    click_to_close.draw(win)


    try :# Wait before closing
        win.getMouse()
        win.close()
    except Exception :
        pass

'''
***************    Task E    ***************
'''
  
def ask_continue():
    """
    Asks user if they want to process another file.
    Returns True for continue (Y), False for quit (N).
    """
    while True:
        response = input("Do you want to select a new data file? Y/N: ").strip().upper()
        if response == "Y":
            data_list.clear()
            return True
        elif response == "N":
            return False
        else:
            print("Please enter Y or N")

def main():
    """
    Main program loop that orchestrates all tasks.
    """
    while True:
        try:
            # Task A: Input validation and file loading
            filename, airport_name, year = load_airport_data()
            
            # Task B: Analyze data and calculate outcomes
            results = analyze_flight_data()
            
            # Display results to console
            display_results(results, filename, airport_name, year)
            
            # Task C: Save results to text file
            save_results_to_file(results, filename, airport_name, year)
            
            # Task D: Create histogram
            airline_code = get_valid_airline_code()
            create_histogram(airline_code, airport_name, year)
            
            # Task E: Ask if user wants to continue
            if not ask_continue():
                print("Thank you. End of run")
                break
                
        except FileNotFoundError:
            print(f"Error: Could not find the file {filename}. Please ensure the file exists in the same directory.")
            continue
        except Exception as e:
            print(f"An error occurred: {e}")
            continue

if __name__ == "__main__":
    main()






