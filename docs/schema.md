
# Dataset Schema Documentation

## Dataset Information

- Dataset Name: NYPD Motor Vehicle Collisions
- Source: Kaggle - NYPD Vehicle Collisions
- Original File: database.csv
- Total Records: 477,732
- Total Columns: 29
- Data Format: CSV
- Domain: Road Traffic Accidents

## Column Descriptions

| Column | Data Type | Description |
|---|---|---|
| UNIQUE KEY | Integer | Unique collision record identifier |
| DATE | DateTime | Date of collision |
| TIME | String | Time of collision |
| BOROUGH | String | NYC borough where collision occurred |
| ZIP CODE | Float | ZIP code of collision location |
| LATITUDE | Float | Latitude coordinate |
| LONGITUDE | Float | Longitude coordinate |
| LOCATION | String | Geographic location |
| ON STREET NAME | String | Main street name |
| CROSS STREET NAME | String | Crossing street name |
| OFF STREET NAME | String | Other street information |
| PERSONS INJURED | Integer | Total injured persons |
| PERSONS KILLED | Integer | Total deaths |
| PEDESTRIANS INJURED | Integer | Injured pedestrians |
| PEDESTRIANS KILLED | Integer | Pedestrian deaths |
| CYCLISTS INJURED | Integer | Injured cyclists |
| CYCLISTS KILLED | Integer | Cyclist deaths |
| MOTORISTS INJURED | Integer | Injured motorists |
| MOTORISTS KILLED | Integer | Motorist deaths |
| VEHICLE 1 TYPE | String | First vehicle involved |
| VEHICLE 2 TYPE | String | Second vehicle involved |
| VEHICLE 3 TYPE | String | Third vehicle involved |
| VEHICLE 4 TYPE | String | Fourth vehicle involved |
| VEHICLE 5 TYPE | String | Fifth vehicle involved |
| VEHICLE 1 FACTOR | String | Contributing factor for vehicle 1 |
| VEHICLE 2 FACTOR | String | Contributing factor for vehicle 2 |
| VEHICLE 3 FACTOR | String | Contributing factor for vehicle 3 |
| VEHICLE 4 FACTOR | String | Contributing factor for vehicle 4 |
| VEHICLE 5 FACTOR | String | Contributing factor for vehicle 5 |

## Target Variable

For the machine learning task, we will derive:

INJURY_OCCURRED

- 1 = At least one person was injured.
- 0 = No person was reported injured.

This variable is derived from PERSONS INJURED.

## Data Quality Observations

- Several columns contain missing values.
- OFF STREET NAME has approximately 87.75% missing values.
- VEHICLE 3, 4, and 5 fields contain many missing values.
- No completely duplicated records were found.
- No duplicate UNIQUE KEY values were found.
- DATE values were successfully converted to datetime format.

## Important Note

The original dataset is preserved in the Data/Raw folder.
Cleaning and analysis are performed using a separate cleaned dataset.
