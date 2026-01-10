import requests
import json

# Aviationstack API
API_KEY = "32ca561b3ea945e991cea6ecaa44f8a5"
BASE_URL = "http://api.aviationstack.com/v1/flights"


def fetch_flight(flight_number):
    #Fetch flight details from Aviationstack API using flight number
    params = {
        "access_key": API_KEY,
        "flight_iata": flight_number.strip().upper(),
        "limit": 1  # fetch only 1 flight for simplicity
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        # Check for API-level errors
        if "error" in data:
            print(f"API Error: {data['error'].get('message')}")
            return None

        # Check if flight exists
        if not data.get("data"):
            print(f"No flight found with number '{flight_number}'. Please check the flight number.")
            return None

        return data

    except requests.exceptions.Timeout:
        print("Error: API request timed out")
        return None

    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
        return None

    except requests.exceptions.RequestException as req_err:
        print(f"Request error occurred: {req_err}")
        return None


def process_flight(flight_data):
    #Extract meaningful information from flight data
    try:
        flight = flight_data["data"][0]
        return {
            "flight_date": flight.get("flight_date"),
            "flight_status": flight.get("flight_status"),
            "airline": flight.get("airline", {}).get("name"),
            "flight_number": flight.get("flight", {}).get("iata"),
            "departure_airport": flight.get("departure", {}).get("airport"),
            "departure_scheduled": flight.get("departure", {}).get("scheduled"),
            "arrival_airport": flight.get("arrival", {}).get("airport"),
            "arrival_scheduled": flight.get("arrival", {}).get("scheduled")
        }
    except Exception as e:
        print(f"Error processing flight data: {e}")
        return {}


def save_to_json(data, filename="output.json"):
    #Save processed data to JSON file

    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
        print(f"Output saved to {filename}")
    except IOError as io_err:
        print(f"File write error: {io_err}")


def main():
    print("=== Aviationstack Flight Lookup ===\n")
    flight_number = input("Enter the flight number (e.g., AA100): ").strip()

    if not flight_number:
        print("No flight number entered. Exiting.")
        return

    print(f"\nFetching details for flight: {flight_number}\n")
    flight_data = fetch_flight(flight_number)

    if not flight_data:
        print("Unable to fetch flight data. Exiting.")
        return

    processed_flight = process_flight(flight_data)
    if not processed_flight:
        print("No flight data available after processing.")
        return

    # Print to terminal
    print("Flight Details:\n")
    print(f"Airline: {processed_flight['airline']}")
    print(f"Flight Number: {processed_flight['flight_number']}")
    print(f"Flight Date: {processed_flight['flight_date']}")
    print(f"Status: {processed_flight['flight_status']}")
    print(f"Departure: {processed_flight['departure_airport']} at {processed_flight['departure_scheduled']}")
    print(f"Arrival: {processed_flight['arrival_airport']} at {processed_flight['arrival_scheduled']}\n")

    # Save to JSON file
    save_to_json(processed_flight)


if __name__ == "__main__":
    main()
