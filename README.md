# Cybersecurity Login Checker

This is a lightweight python project where I applied regex and parsing techniques that I recently learned in the Google Cybersecurity course, along with my previous Python experience from the FreeCodeCamp certificate I completed in September. 
__________

## Why this Project?

I wanted to use this knowledge in real-world security concepts

The project is designed to help detect brute-force attacks and potentially malicious activities, such as logins from IP addresses outside the organization's network.

Perfect for learning log parsing, regex, and security monitoring.
__________

## Features

- Extracts usernames and IP addresses from login attempt logs using regex pattern.
- Detects users with more than 5 login attempts.
- Detects users logging from multiple IP addresses.
- Flags suspicious accounts and activities.
__________

## Requirements

- Python 3.x version
- No additional libraries required (uses 're' and 'collections')

- If you would like to use this for other types of log files, you can update the regex pattern to match the format of your log file.
__________

## Example output

Username: jane_smith

Total logins: 15

IP addresses used: 1.135.83.118, 6.160.152.210, 213.228.242.27, 29.97.194.22, 175.189.162.222, 156.198.161.8, 43.206.45.102, 126.236.18.117, 145.17.22.24, 15.112.128.81, 3.176.210.137, 170.250.87.89, 62.231.62.36, 122.28.161.166, 39.165.170.65
__________________________________________________

