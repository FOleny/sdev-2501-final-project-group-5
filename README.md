# Data Science Final Project
**Group 5**
*A table to circumvent merge conflicts.*  
If you alter a file, notify the owner:
| owner | files |
| ---: | --- |
| Fraser | [GeoPandasExample.ipynb](./notebooks/GeoPandasExample.ipynb) |
| Peter | |
| Viktor | |
| Cody | |
| Jacob | |

## Setup
*The project's requirements are stored so you can use a virtual environment and avoid clogging up your device. Though, you're welcome to.*

1. Create and enter virtual environment
`py -m venv venv`, `. venv/Scripts/activate`
2. Install dependencies
`pip install -r requirements.txt`

## Data
### Source
- [Fire Response_Current and Historical](https://data.edmonton.ca/Emergency-Services/Fire-Response_Current-and-Historical/7hsn-idqi), City of Edmonton Open Data. About 976,000 rows from 2011 to now.
- [City of Edmonton Neighbourhoods (Map View)](https://data.edmonton.ca/City-Administration/City-of-Edmonton-Neighbourhoods-Map-View-/wps4-8auk), City of Edmonton Open Data.

### Download more fire response data
The export from the portal web page gives only a few recent days. To get full years, run the download script from the repo root:

`python scripts/download_fire_data.py --year 2025`

The script writes `data/Edmonton_Fire_Response_2025.geojson`. One year is about 46 MB. Use `--since 2021` to get several years in one file. GitHub rejects files over 100 MB, so do not commit a file of several years.
### Cleaned file
[path to clean data, stored in the repo, as a .csv]


#### Link to Slides
[Presentation Link]( https://naitca-my.sharepoint.com/:p:/g/personal/poh2_nait_ca/IQA9UdB3a51bS5rWvlK9bdqUAQKerF5sNpVmlAAZWaZPRbY?e=ZDY20J)

## Presentation Reference
*Taken from [Brightspace](https://lms.nait.ca/d2l/lms/dropbox/user/folder_submit_files.d2l?ou=184587&db=260752)*
### Overview
In this final assessment, you will work in a small group to present a clear, data-informed story using a shared dataset or theme. The purpose of this presentation is to communicate your findings through a focused narrative, effective visuals, and clear verbal explanation. Your presentation should identify one key insight, explain how the insight was developed from the data, and demonstrate thoughtful consideration of limitations and ethical issues.

Your presentation will be delivered live during the last day of the class. Presentations should be between 10-14 minutes in length, with a hard-stop at 14 minutes. For this reason, you should rehearse with a timer to ensure you can complete within this time frame.

If any of your teammates are unable to present live due to extenuating circumstances out of your control, please communicate with your instructor as soon as possible to determine an alternate arrangement (such as presenting on an earlier date).

### Presentation Structure
You will create and deliver a professional presentation to your target audience. Your presentation should contain:

- Context and Question
  - Introduce the dataset and what it contains.
  - Explain why the topic matters to your target audience.
- Exploration Summary
  - Briefly describe what you explored.
  - Identify what stood out.
- Key Insight
  - Present one clear message extracted from the data.
- Explanatory Visualization
  - Walk the audience through the visuals.
  - Explain your design choices.
- Limitations and Ethics
  - Explain what the audience should be cautious about when interpreting the findings.

### Deliverables
- One group presentation delivered in class, accompanied by a concise verbal explanation of your key insight, limitations, and ethical considerations.
- A slide deck that supports your presentation, including at least one clear explanatory visual created in Python.
- While other teams present, submit at least one thoughtful question per presentation you watch through the class question form. Questions should connect to the team's insight, visuals, limitations, or ethics. Each team will receive its questions after class. Students earn participation credit for submitting meaningful questions for every presentation they attend.

### Submission Requirements
Submit your group slide deck to BrightSpace, and have your presentation ready to present on the scheduled day (i.e. open on your computer and ready to share-screen in Teams) and uploaded to the location specified by your instructor.

- Ensure that the file is clearly named, organized appropriately, and ready to present at the start of class on the scheduled day.
- All group members are expected to contribute to the presentation and to speak during the presentation.
- In an appendix within your presentation, please detail how each team member contributed to the project; however this should not be spoken to as part of your live presentation.

### Evaluation Criteria
"You will be evaluated using the rubric in BrightSpace."  
*such a rubric does not exist here's the "rubric"*

<img width="613" height="336" alt="image" src="https://github.com/user-attachments/assets/0d1150b4-6e1e-4f3c-86bb-51c867c2834a" />

Peer Feedback: Each student will complete a short peer feedback form to reflect on group collaboration and individual contribution. This feedback will be used to inform the Group collaboration and contribution criterion in the rubric.

### Submission Deadline
"See Brightspace calendar."  
*It's December 15th at 10, so we should have the presentation done by the night before.*

### Academic Integrity
Ensure that your contribution to the presentation reflects your own understanding and effort. Follow course expectations for academic integrity, cite any external data sources or references you use, and be transparent about any tools that supported your work.
