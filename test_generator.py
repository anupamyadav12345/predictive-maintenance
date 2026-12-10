
import pandas as pd

from src.data_generator import SensorGenerator


df = pd.read_csv("data/ai4i2020.csv")

generator = SensorGenerator(df)

for i in range(25):

    reading = generator.generate()

    print(f"\nSensor Reading {i + 1}")
    print(reading)
