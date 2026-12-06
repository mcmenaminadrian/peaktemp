import pandas as pd
import matplotlib.pyplot as plt
import pyextremes
from pyextremes import EVA, get_return_periods

new_data_frame = pd.read_pickle("fixed_temp_data_frame.pkl")
new_data_frame.dropna()
# plot distribution of max_air_temp
#plt.figure(figsize=(10, 6))
#plt.hist(new_data_frame['max_air_temp'], bins=30, color='skyblue', edgecolor='black')
#plt.title('Distribution of Max Air Temperature', fontsize=16)
#plt.xlabel('Min Air Temperature (°C)', fontsize=14)
#plt.show()
if __name__ == "__main__":
    new_series_max = pd.Series(new_data_frame["max_air_temp"].values, index=new_data_frame["ob_end_time"].values)
    new_series_min = pd.Series(new_data_frame["min_air_temp"].values, index=new_data_frame["ob_end_time"].values)
    for years in range(1874, 1975):
        start_year = pd.to_datetime(str(years), unit="Y")
        end_year = pd.to_datetime(str((years + 50)), unit="Y")
        end_year = end_year - pd.Timedelta(days=1)
        test_series = new_series_max[start_year:end_year]
        model = EVA(test_series)
        model.get_extremes(method="BM", extremes_type="high")
        print("Start year is ... ", years)
        print(model)
        input("Press enter to continue")
    print("COMPLETE")
        
#new_series = pd.Series(new_data_frame["max_air_temp"].values, index=new_data_frame["ob_end_time"].values)
#model = EVA(new_series)
#model.get_extremes(method="BM", extremes_type="low")
#model.plot_extremes()
#plt.show()
#input("wait for next...")
#model.fit_model()
#print(model)
#if __name__ == "__main__":
#    #model.plot_diagnostic(alpha=0.95)
#    summary = model.get_summary(return_period=[25, 50, 100, 150, 200], alpha=0.95, n_samples=1000,)
#    print(summary)
#plt.show()