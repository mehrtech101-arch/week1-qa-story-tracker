stories = []  

print("=== QA story tracker ===")

story = {
    "Story Number": "PL-28628",
    "Feature": "AZ UW Issues",
    "Sprint": "208",
    "Enviornment": "PSDEV",
    "Severity": "Medium",
    "Status": "Open",
    "Defects": "0"
}
stories.append(story)    

story1 = {
    "Story Number": "PL-29461",
    "Feature": "AZ UW Issues",
    "Sprint": "208",
    "Enviornment": "PSDEV",
    "Severity": "High",
    "Status": "Open",
    "Defects": "0"
}
stories.append(story1)

for s in stories:   
    print(s["Story Number"], "-", s["Severity"])

