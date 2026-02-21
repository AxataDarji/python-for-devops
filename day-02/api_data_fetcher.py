import requests
import json

URLHAUS_API = "https://urlhaus-api.abuse.ch/v1/url/"


def check_url_reputation(target_url):
    # Check if a URL is malicious using URLhaus API
    payload = {
        "url": target_url
    }

    headers = {
        # MUST include contact info or URLhaus returns 401
        "User-Agent": "AxataDarji-DevOps-Assignment (contact: axatahalifax@gmail.com)",
        "Content-Type": "application/x-www-form-urlencoded"
    }

    try:
        response = requests.post(
            URLHAUS_API,
            data=payload,
            headers=headers,
            timeout=10
        )
        response.raise_for_status()
        return response.json()

    except requests.exceptions.Timeout:
        print("Error: API request timed out")
        return None

    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
        return None

    except requests.exceptions.RequestException as req_err:
        print(f"Request error occurred: {req_err}")
        return None


def process_response(api_data):
    # Extract meaningful security information from response
    try:
        return {
            "query_status": api_data.get("query_status"),
            "url": api_data.get("url"),
            "malware_status": api_data.get("threat"),
            "host": api_data.get("host"),
            "date_added": api_data.get("date_added"),
            "tags": api_data.get("tags", []),
            "blacklists": api_data.get("blacklists", {})
        }

    except Exception as e:
        print(f"Error processing response: {e}")
        return {}


def save_to_json(data, filename="output.json"):
    # Save processed output to JSON file
    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
        print(f"Output saved to {filename}")

    except IOError as io_err:
        print(f"File write error: {io_err}")


def main():
    test_url = "https://www.google.ca/maps"

    print("Checking URL reputation using URLhaus...\n")

    api_response = check_url_reputation(test_url)

    if not api_response:
        print("No data received from API")
        return

    processed_data = process_response(api_response)

    # Print output to terminal
    print("Scan Result:")
    for key, value in processed_data.items():
        print(f"{key}: {value}")

    print()

    # Save to file
    save_to_json(processed_data)


if __name__ == "__main__":
    main()
