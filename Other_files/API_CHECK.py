import requests
import csv

# ... (your json_extract function is defined here)

payload = {}
headers = {
    # Replace the auth token here with your own token - the auth token starts after the word "Bearer"
    'Authorization': 'Bearer token',
    'Content-Type': 'application/json',
    'Cookie': 'cookie_value'
}

DUNS_list = [39290504, 966283939]

# Create lists to store the extracted data and the DUNS numbers that encountered errors
data_list = []
error_duns_list = []

for Duns in DUNS_list:
    url = "https://plus.dnb.com/v1/match/cleanseMatch?duns={}".format(Duns)
    print("------------------------------------------------")
    print('Duns Number:', Duns)

    try:
        # Getting the JSON response from DNB
        response = requests.request("GET", url, headers=headers, data=payload)
        response.raise_for_status()  # Raise an exception for 4xx or 5xx errors

        # Parse the JSON response
        data = response.json()

        # Extract the required elements
        candidates = data.get("matchCandidates", [])  # List of match candidates (usually just one)
        if candidates:
            candidate = candidates[0]  # Assuming only one candidate is returned
            organization = candidate.get("organization", {})
            primary_address = organization.get("primaryAddress", {})
            address_country = primary_address.get("addressCountry", {})
            address_region = primary_address.get("addressRegion", {})
            
            Duns1 = organization.get("duns")
            Name = organization.get("primaryName")
            Addrline1 = primary_address.get("streetAddress", {}).get("line1")
            Addrline2 = primary_address.get("streetAddress", {}).get("line2")
            countrycode = address_country.get("isoAlpha2Code")
            City = primary_address.get("addressLocality", {}).get("name")
            State = address_region.get("abbreviatedName")
            PostalCode = primary_address.get("postalCode")

            # Append the extracted data to the data_list
            data_list.append([Duns1, Name, Addrline1, Addrline2, City, State, PostalCode, countrycode])
        else:
            # If no match candidates found, log as an error
            error_duns_list.append(Duns)

    except requests.exceptions.RequestException as e:
        # If there's an error with the API request, log as an error
        print("Error:", e)
        error_duns_list.append(Duns)

# CSV file path
csv_file_path = "path/to/save/extracted_data.csv"  # Replace this with the desired path

# Column names
column_names = ['DUNS', 'Name', 'Addrline1', 'Addrline2', 'City', 'State', 'PostalCode', 'countrycode']

# Write data to CSV file
with open(csv_file_path, mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(column_names)  # Write the column names as the first row
    writer.writerows(data_list)    # Write the extracted data rows

print("Data exported to CSV successfully!")

# Print the DUNS numbers that encountered errors and their count
print("Number of errors:", len(error_duns_list))
print("Error DUNS numbers:", error_duns_list)
