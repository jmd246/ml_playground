import pandas as pd
import matplotlib.pyplot as plt
from pandas import DataFrame

"""
House	Size (sq ft)	Bedrooms	Price
A	800	1	160,000
B	1,000	2	200,000
C	1,200	2	240,000
D	1,500	3	300,000
E	2,000	4	400,000
F	2,500	4	500,000
G	3,000	5	600,000





"""


class HouseData:
    # read data from csv file
    def __init__(self, file_path):
        if file_path:
            if not file_path.endswith(".xls") and not file_path.endswith(".csv"):
                raise ValueError("File must be a CSV or Excel file")
            if file_path.endswith(".xls"):
                self._data = pd.read_excel(file_path, engine="xlrd")
            else:
                chunks: list[DataFrame] = []

                for chunk in pd.read_csv(file_path, chunksize=10000):
                    if chunk.empty:
                        raise ValueError("CSV file is empty")
                    chunks.append(chunk)
                self._data = pd.concat(chunks, axis=0)

    def get_data(self):
        return self._data
