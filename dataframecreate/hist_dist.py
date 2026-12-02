import pandas as pd
import matplotlib.pyplot as plt
import pyextremes
from pyextremes import EVA

new_data_frame = pd.read_pickle("fixed_temp_data_frame.pkl")

# plot distribution of max_air_temp
#plt.figure(figsize=(10, 6))
#plt.hist(new_data_frame['max_air_temp'], bins=30, color='skyblue', edgecolor='black')
#plt.title('Distribution of Max Air Temperature', fontsize=16)
#plt.xlabel('Min Air Temperature (°C)', fontsize=14)
#plt.show()
new_series = pd.Series(new_data_frame["max_air_temp"].values, index=new_data_frame["ob_end_time"].values)
model = EVA(new_series)
model.get_extremes(method="BM", block_size="365.25")

model.plot_extremes()