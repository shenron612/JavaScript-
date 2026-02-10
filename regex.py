import re

# Example text
text = """
Hello John, please contact me at john.doe@example.com.
You can also reach my colleague at jane_smith@work-mail.org or admin@company.co.uk.
"""

# Regex pattern for emails
pattern = r'[\w\.-]+@[\w\.-]+\.\w+'

# Use re.findall to get all matches
emails = re.findall(pattern, text)

print(emails)


