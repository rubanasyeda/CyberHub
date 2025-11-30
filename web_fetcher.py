import requests
from tabulate import tabulate
import pandas as pd

# # Define business types
# business_types = [
#     BusinessType("Non-IT", ["physical security", "hardware", "devices"]),
#     BusinessType("E-commerce", ["payment", "credit card", "online transaction"]),
#     BusinessType("Healthcare", ["medical", "patient", "health"]),
# ]

template_columns = [
    "Identifiable Risks",
    "Description",
    "Question to Ask",
    "Risk Cost",
    "Mitigation Strategy",
    "Implementation Guideline"
]

# Default values or logic for missing fields
default_values = {
    "Question to Ask": lambda risk: f"Have you implemented measures to address {risk}?",
    "Risk Cost": "Medium",  # Default risk cost
    "Mitigation Strategy": "Review security policies and provide training for staff.",
    "Implementation Guideline": "Follow industry best practices and update systems regularly."
}
Feed_urls = [
        "https://www.wired.com/feed/category/security/latest/rss",
        "https://sdtimes.com/feed/",
        "https://feeds.feedburner.com/TheHackersNews",
        "https://www.bleepingcomputer.com/feed/",
        "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
    ]

class BusinessType:
    def __init__(self, name, relevant_keywords):
        self.name = name
        self.relevant_keywords = relevant_keywords

    def filter_vulnerabilities(self, vulnerabilities):
        """
        Filter vulnerabilities based on relevant keywords for this business type.
        :param vulnerabilities: List of vulnerabilities (from JSON).
        :return: List of relevant vulnerabilities.
        """
        relevant_vulnerabilities = []
        for vuln in vulnerabilities:
            description = vuln.get("shortDescription", "").lower()
            if any(keyword.lower() in description for keyword in self.relevant_keywords):
                relevant_vulnerabilities.append(vuln)
        return relevant_vulnerabilities

# Fetch JSON data
def fetch_cybersecurity_data(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        return data.get("vulnerabilities", [])
    except Exception as e:
        print(f"Error fetching data: {e}")
        return []

# Main program
if __name__ == "__main__":
    url = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
    # List of RSS feed URLs to scrape
    vulnerabilities = fetch_cybersecurity_data(url)
    
    # Map vulnerabilities to the Excel template format
    formatted_data = [
        {
            "Identifiable Risks": vuln.get("vulnerabilityName", ""),
            "Description": vuln.get("shortDescription", ""),
            "Question to Ask": vuln.get("questionToAsk", ""),
            "Risk Cost": vuln.get("riskCost", ""),
            "Mitigation Strategy": vuln.get("mitigationStrategy", ""),
            "Implementation Guideline": vuln.get("implementationGuideline", "")
        }
        for vuln in vulnerabilities
    ]

    new_data = pd.DataFrame(formatted_data, columns=template_columns)

    # Load the existing Excel template
    template_file = "cybersecurity_template.xlsx"
    existing_df = pd.read_excel(template_file)

    for col in template_columns:
        if new_data[col].isnull().all() or (new_data[col] == "").all():
            if callable(default_values.get(col)):
                # Generate dynamically based on "Identifiable Risks"
                print(f"Populating {col} dynamically.")
                new_data[col] = new_data["Identifiable Risks"].apply(default_values[col])
            else:
                # Use static default values
                print(f"Filling {col} with static default value.")
                new_data[col] = default_values.get(col, "")

    # Merge the new data into the existing template, updating rows with matching "Identifiable Risks"
    for _, row in new_data.iterrows():
        mask = existing_df["Identifiable Risks"] == row["Identifiable Risks"]
        if mask.any():
            # Update matching rows
            existing_df.loc[mask, template_columns] = row
        else:
            # Append new rows
            existing_df = pd.concat([existing_df, pd.DataFrame([row])], ignore_index=True)

    # Save back to the same Excel file
    existing_df.to_excel(template_file, index=False, engine="openpyxl")

    print(f"Template updated directly in {template_file}")