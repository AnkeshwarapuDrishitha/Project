import pandas as pd
df=pd.read_csv("sample_energy.csv",parse_dates=['timestamp'])
print(df.head(3))
df['year']=df['timestamp'].dt.year
print(df.head(3))
df['hour']=df['timestamp'].dt.hour
df['day']=df['timestamp'].dt.day_name
df['week']=df['timestamp'].dt.day_of_week
print(df.tail(5))
print(df.head(20))  