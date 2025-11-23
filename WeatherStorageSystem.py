class WeatherRecord:
    def __init__(self, date, city, temperature):
        self.date = date
        self.city = city
        self.temperature = temperature


class WeatherStorage:
    def __init__(self, years, cities):
        self.years = years
        self.cities = cities
        self.sentinel = -9999 

        self.temp_data = [[self.sentinel for _ in range(len(cities))] for _ in range(len(years))]
        self.city_index = {city: idx for idx, city in enumerate(cities)}
        self.year_index = {year: idx for idx, year in enumerate(years)}

    def insert_record(self, record: WeatherRecord):
        year = int(record.date.split('/')[-1])
        if year in self.year_index and record.city in self.city_index:
            r = self.year_index[year]
            c = self.city_index[record.city]
            self.temp_data[r][c] = record.temperature
        else:
            print(f"Invalid city/year: {record.city}, {year}")

    def delete_record(self, city, year):
        if year in self.year_index and city in self.city_index:
            r = self.year_index[year]
            c = self.city_index[city]
            self.temp_data[r][c] = self.sentinel
        else:
            print(f"Invalid delete request for {city}, {year}")

    def retrieve(self, city, year):
        if year in self.year_index and city in self.city_index:
            r = self.year_index[year]
            c = self.city_index[city]
            temp = self.temp_data[r][c]
            if temp == self.sentinel:
                print(f"No data available for {city} in {year}")
            else:
                print(f"Temperature in {city} for {year}: {temp}°C")
        else:
            print("Invalid city/year")

    def row_major_access(self):
        print("\nRow-major access (year-wise):")
        for i, year in enumerate(self.years):
            print(f"Year {year}: ", end="")
            for j, city in enumerate(self.cities):
                print(f"{self.temp_data[i][j]:>6}", end=" ")
            print()

    def column_major_access(self):
        print("\nColumn-major access (city-wise):")
        for j, city in enumerate(self.cities):
            print(f"City {city}: ", end="")
            for i, year in enumerate(self.years):
                print(f"{self.temp_data[i][j]:>6}", end=" ")
            print()

    def handle_sparse_data(self):
        print("\nSparse data report:")
        for i, year in enumerate(self.years):
            for j, city in enumerate(self.cities):
                if self.temp_data[i][j] == self.sentinel:
                    print(f"Missing data → {city} in {year}")

    def analyze_complexity(self):
        print("\nTime Complexity:")
        print("Insert: O(1)")
        print("Delete: O(1)")
        print("Retrieve: O(1)")
        print("Row/Column Access: O(n*m)")
        print("\nSpace Complexity: O(n*m) for data storage")

years = [2022, 2023, 2024]
cities = ["Delhi", "Mumbai", "Chennai"]

ws = WeatherStorage(years, cities)

ws.insert_record(WeatherRecord("15/07/2022", "Delhi", 35.6))
ws.insert_record(WeatherRecord("20/08/2023", "Mumbai", 29.2))
ws.insert_record(WeatherRecord("05/06/2024", "Chennai", 33.1))

ws.retrieve("Delhi", 2022)
ws.retrieve("Mumbai", 2023)
ws.retrieve("Chennai", 2024)

ws.row_major_access()
ws.column_major_access()

ws.delete_record("Delhi", 2022)
ws.handle_sparse_data()

ws.analyze_complexity()
