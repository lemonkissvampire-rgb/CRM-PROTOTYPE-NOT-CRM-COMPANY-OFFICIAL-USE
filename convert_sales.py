import csv
import json

csv_file = 'Ag-Drone Sales Pitch - Humanizing Ag-Drone Sales Pitch.csv'
js_file = 'sales_data_array.txt'

sales = []
with open(csv_file, mode='r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        # Mapping: Sale ID -> saleId, Date -> date, Drone Model -> droneModel, Ag-Category -> category, Units -> units, Unit Price -> unitPrice, City (Philippines) -> region
        sale = {
            'saleId': row['Sale ID'],
            'date': row['Date'],
            'droneModel': row['Drone Model'],
            'category': row['Ag-Category'],
            'units': int(row['Units']),
            'unitPrice': row['Unit Price'].replace(' PHP', '').replace(',', ''),
            'region': row['City (Philippines)']
        }
        sales.append(sale)

with open(js_file, mode='w', encoding='utf-8') as f:
    f.write('window.allSales = ' + json.dumps(sales, indent=4) + ';')

print(f"Successfully converted {len(sales)} sales records.")
