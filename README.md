# Data Science Final Project
**Group 5**
*A table to circumvent merge conflicts.*  
If you alter a file, notify the owner:
| owner | files |
| ---: | --- |
| Fraser | [GeoPandasExample.ipynb](./notebooks/GeoPandasExample.ipynb), [CallsByNeighbourhood.ipynb](./notebooks/CallsByNeighbourhood.ipynb), [EventsByNeighbourhood.ipynb](./notebooks/EventsByNeighbourhood.ipynb), [EventDurationByNeighbourhoodPerType](./notebooks/EventDurationByNeighbourhoodPerType.ipynb) |
| Peter | [DispatchesPerMonth.ipynb](./notebooks/DispatchesPerMonth.ipynb), [FireCallsPerWeek.ipynb](./notebooks/FireCallsPerWeek.ipynb), [FireCallsTimeOfDay.ipynb](./notebooks/FireCallsTimeOfDay.ipynb) |
| Viktor | [DistributionOfEventType.ipynb](./notebooks/DistributionOfEventType.ipynb), [MeanEventDuration.ipynb](./notebooks/MeanEventDuration.ipynb) |
| Cody | [EventTypesByMonth.ipynb](./notebooks/EventTypesByMonth.ipynb), [EventDurationByType.ipynb](./notebooks/EventDurationByType.ipynb) |
| Jacob | [EventDurationByNeighbourhoods.ipynb](./notebooks/EventDurationByNeighbourhoods.ipynb) |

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
