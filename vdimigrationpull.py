import boto3
import configparser
import os
import csv

# List of bundle names to filter for
bundle_name_filters = [
'DEV-SUPPORT_Bundle_November2022",
"CMSRA_New",
"CSMRA_December2022",
"DEV-SUPPORT_Bundle_January2023",
"SAP_Dev_Image_Bundle",
"SAP-Development-Image",
"SAP-Development-Bundle"

# Step 1: List available profiles from ~/.aws/credentials
credentials_path = os.path.expanduser('~/.aws/credentials')
config = configparser.ConfigParser()
config.read(credentials_path)
profiles = config. sections()

print("Available AWS profiles:")
for idx, profile in enumerate(profiles):
print(f"{idx+1}: {profile}")

while True:
try:
choice = int(input("Enter the number of the AWS profile you want to use:
if 1 <= choice <= len(profiles):
selected_profile = profiles[choice - 1]
break
else:
print("Invalid selection. Please try again.")
except ValueError:
print("Please enter a valid number.")

# Step 2: Initialize Boto3 session with selected profile and region
session = boto3.Session(profile_name=selected_profile, region_name='ca-central-1')
client = session.client('workspaces')

# Step 3: Get bundle IDs matching the specified names
matching bundle ids = []
response = client.describe_workspace_bundles()
for bundle in response['Bundles']:
if bundle.get('Name', '') in bundle_name_filters:
matching_bundle_ids.append(bundle['BundleId'])

if not matching_bundle_ids:
print("No matching bundles found in ca-central-1.")
exit(0)

# Step 4: Collect all WorkSpaces data for the matching bundles
workspaces_data = []
paginator = client.get_paginator('describe_workspaces')
for page in paginator.paginate():
for ws in page['Workspaces']:
if ws['BundleId'] in matching_bundle_ids:
workspaces_data. append(ws)

if not workspaces_data:
print("No WorkSpaces found using the specified bundles in ca-central-1.")
exit(0)

# Step 5: Write to CSV
output_dir = r"C:\temp"
output_file = os.path.join(output_dir, "migration.csv")
os.makedirs(output_dir, exist_ok=True)

# Get all possible keys across all WorkSpaces for the header
all_keys = set()
for ws in workspaces_data:
all_keys.update(ws.keys())
header = sorted(all_keys)

with open(output_file, mode='w', newline='', encoding='utf-8') as f:
writer = csv.DictWriter(f, fieldnames=header)
writer.writeheader()
for ws in workspaces_data:
# Ensure all keys are present for each row
row = {key: ws.get(key, "") for key in header}
writer.writerow(row)

print(f"\nMigration data has been written to {output_file}")
