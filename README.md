# QA Story Tracker
A simple Python program that tracks QA users stories within a sprint, So testers can quickly organize and retrieve story.

## Purpose
During a sprint, QA works across many user stories at once. WHen business or other team ask about a specfic story, its status, or its coverage, that information needs to be easy to find.

## Problem It Solves
Story info normally lives across tools and is scatterd. This tracker keeps all the important info for each QA story togethere in a single structured list, ready on demand.

## Features

- Stores multiple QA stories, each with labeled fields
- Tracks Story Number, Feature, Sprint, Environment, Severity, Status, and Defects
- Prints selected fields for each story in a readable format

## Technologies Used

- Python 3.14

## How to Run

1. Make sure Python is installed.
2. Open a terminal in the project folder.
3. Run: python story_tracker.py

## Example Output
=== QA Story Tracker ===
PL-28628 - Medium
PL-29461 - High

## Known Limitations

- Stories are hard-coded in the file; there is no way to add them interactively yet.
- Data is stored only in memory and is not saved when the program closes.

## Future Improvements

- Add an interactive menu to add, view, and manage stories
- Save stories to a file so data persists between runs
- Add input validation