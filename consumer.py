import requests
import json

# API SERVER ADDRESS
BASE_URL = "http://127.0.0.1:5000"


def send_request(method, endpoint, data=None):

    url = BASE_URL + endpoint

    print("\n===================================")
    print("          REQUEST DETAILS")
    print("===================================")
    print("HTTP METHOD:", method)
    print("ENDPOINT:", endpoint)

    try:
        response = requests.request(
            method=method,
            url=url,
            json=data,
            timeout=10
        )

        print("\n===================================")
        print("          API RESPONSE")
        print("===================================")
        print("STATUS CODE:", response.status_code)

        try:
            result = response.json()
            print(json.dumps(result, indent=4))

        except ValueError:
            print(response.text)

    except requests.exceptions.ConnectionError:
        print("ERROR: Cannot connect to the API server.")

    except requests.exceptions.Timeout:
        print("ERROR: Request timed out.")

    except requests.exceptions.RequestException as error:
        print("ERROR:", error)


def main():

    while True:

        print("\n===================================")
        print("       MINI TOURNAMENT SCOREBOARD")
        print("           CONSUMER SCRIPT")
        print("===================================")

        print("[1] Welcome Message")
        print("[2] View All Matches")
        print("[3] View Match Standings")
        print("[4] Update Match Scores")
        print("[5] Exit")

        choice = input("\nSelect an action: ")

        # OPTION 1: GET WELCOME MESSAGE
        if choice == "1":

            send_request(
                "GET",
                "/"
            )

        # OPTION 2: GET ALL MATCHES
        elif choice == "2":

            send_request(
                "GET",
                "/matches"
            )

        # OPTION 3: GET MATCH STANDINGS
        elif choice == "3":

            match_id = input("Enter Match ID: ")

            if not match_id.isdigit():
                print("Invalid Match ID!")
                continue

            send_request(
                "GET",
                f"/matches/{match_id}/standings"
            )

        # OPTION 4: PATCH MATCH SCORES
        elif choice == "4":

            match_id = input("Enter Match ID: ")

            if not match_id.isdigit():
                print("Invalid Match ID!")
                continue

            print("\nEnter the JSON body required by their API.")
            print("Example: {\"team1_score\": 3, \"team2_score\": 2}")

            try:
                data = json.loads(
                    input("Enter score data: ")
                )

                if not isinstance(data, dict):
                    print("Invalid input! Enter a JSON object.")
                    continue

                send_request(
                    "PATCH",
                    f"/matches/{match_id}/score",
                    data
                )

            except json.JSONDecodeError:
                print("Invalid JSON format!")

        # OPTION 5: EXIT
        elif choice == "5":

            print("\nExiting Consumer Script...")
            print("Thank you for using Mini Tournament Scoreboard!")
            break

        else:

            print("\nInvalid choice! Please try again.")


if _name_ == "_main_":
    main()