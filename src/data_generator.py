
import numpy as np
import pandas as pd


class SensorGenerator:

    def __init__(self, dataframe):

        self.dataframe = dataframe
        self.counter = 0

    def generate(self):

        row = self.dataframe.sample(1).iloc[0]

        reading = {
            "Air temperature [K]":
                float(row["Air temperature [K]"]),

            "Process temperature [K]":
                float(row["Process temperature [K]"]),

            "Rotational speed [rpm]":
                float(row["Rotational speed [rpm]"]),

            "Torque [Nm]":
                float(row["Torque [Nm]"]),

            "Tool wear [min]":
                float(row["Tool wear [min]"])
        }

        self.counter += 1

        # Simulate small sensor variations.
        for key in reading:
            reading[key] += np.random.normal(
                0,
                abs(reading[key]) * 0.01
            )

        # Simulate missing sensor readings.
        if self.counter % 20 == 0:

            missing_sensor = np.random.choice(
                list(reading.keys())
            )

            reading[missing_sensor] = None

        return reading
