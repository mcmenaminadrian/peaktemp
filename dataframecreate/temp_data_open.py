import csv
import pandas as pd
import matplotlib.pyplot as plt
import os
import re
from processstempframe import fix_data_frame
# set some basic parameters

# new_data_frame = fix_data_frame()
# raise SystemExit("Exiting after creating new data frame from pickle file.")

years = range(1865, 2026)

# empty data structs to hold later results
rows = []
Observation_End_Time = []
Observation_Hour_Count = []
Max_Air_Temp = []
Min_Air_Temp = []

# list of headings we want
zip_strip = ['ob_end_time', 'ob_hour_count', 'max_air_temp', 'min_air_temp']
# elements of the file name
core_file_name_string = "/Users/adrian/Desktop/Temperature_project/raw_data/places/COMPSET202607/dap.ceda.ac.uk/badc/ukmo-midas-open/data/uk-daily-temperature-obs/"
dataset_version_string = "dataset-version-202607/"
dataset_version_number = re.findall(r'\d+', dataset_version_string)[0]
county_file_string = "armagh"
station_string_name = "01530_armagh"
file_path_string = core_file_name_string + dataset_version_string + county_file_string + "/" +station_string_name + "/" + "qc-version-1/"
file_name_string = "midas-open_uk-daily-temperature-obs_dv-" + dataset_version_number + "_" + county_file_string + "_" + station_string_name + "_qcv-1_"
# Open each year file in turn and read the data into a dataframe, then process it to fix any issues with the data.
for year in years:
    file_path = file_path_string + file_name_string + str(year) + ".csv"
    with open(file_path) as readings_file:
        for n in range(93):
            readings_file.readline() # skip the first 93 lines of the file, which are header information
        csv_readings = csv.DictReader(readings_file)
        #fields = next(csv_readings)
        for row in csv_readings:
            if row.get(zip_strip[0]) == 'end data':
                break
            Observation_End_Time.append(row.get(zip_strip[0]))
            Observation_Hour_Count.append(row.get(zip_strip[1]))
            Max_Air_Temp.append(row.get(zip_strip[2]))
            Min_Air_Temp.append(row.get(zip_strip[3]))

data = {
    zip_strip[0]:Observation_End_Time,
    zip_strip[1]:Observation_Hour_Count,
    zip_strip[2]:Max_Air_Temp,
    zip_strip[3]:Min_Air_Temp
}
temp_data_frame = pd.DataFrame(data)
print(temp_data_frame)
pickle_name = station_string_name + "_temp_data_frame.pkl"
temp_data_frame.to_pickle(pickle_name)
#new_data_frame = fix_data_frame()
# Now repair the data
new_data_frame = fix_data_frame(temp_data_frame)
new_data_frame.to_pickle(station_string_name + "_fixed_temp_data_frame.pkl")
title_for_graph = station_string_name + " Daily Max and Min Temperatures"
new_data_frame.plot(kind='line', x='ob_end_time', y=['max_air_temp', 'min_air_temp'], title=title_for_graph, grid=True)
plt.show()