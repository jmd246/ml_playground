from re import sub

from data import HouseData


def main():

    # print the dsata set
    house_data = HouseData("resources/AmesHousing.xls").get_data()
    # will take a while to load the large dataset
    #  instead of loading the entire dataset at once, we can load it in chunks using the load_large_dataset method. This will help reduce memory usage and improve performance when working with large datasets.
    # print(house_data.get_data().to_markdown())

    # let look at the data
    print(house_data.shape)
    print(house_data.info)
    print(house_data.describe)
    print(house_data.isnull().sum().sort_values(ascending=False))
    X = ...
    y = house_data["SalePrice"]
    # remove PID SalePrice and Order
    X = house_data.drop(columns=["PID", "Order", "SalePrice"])
    print(y.shape)
    print(X.shape)


if __name__ == "__main__":
    main()
