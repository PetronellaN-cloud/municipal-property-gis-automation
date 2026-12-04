from pathlib import Path
import csv
import re
import openpyxl

base = Path.home() / 'Project_001_Synthetic_Data'
source = base / 'test_outputs'
destination = base / 'github_ready' / 'sample_outputs'
destination.mkdir(parents=True, exist_ok=True)

def sanitise(value):
    if not isinstance(value, str):
        return value
    value = re.sub(re.escape(str(source)), 'sample_outputs', value, flags=re.IGNORECASE)
    value = re.sub(re.escape(str(base)), 'sample_data', value, flags=re.IGNORECASE)
    return value.replace('\\', '/')

report_names = {'Cleaning_Report': 'Cleaning_Report.csv', 'RDS_QA': 'RDS_QA.csv', 'Municipal_Property_Report': 'Municipal_Property_Report.xlsx'}
for prefix, new_name in report_names.items():
    files = sorted(source.glob(prefix + '_*' + Path(new_name).suffix), key=lambda p: p.stat().st_mtime, reverse=True)
    if not files:
        print('Missing:', prefix)
        continue
    file = files[0]
    target = destination / new_name
    if file.suffix.lower() == '.csv':
        with open(file, 'r', encoding='utf-8-sig', newline='') as f:
            rows = list(csv.reader(f))
        with open(target, 'w', encoding='utf-8-sig', newline='') as f:
            writer = csv.writer(f)
            writer.writerows([sanitise(value) for value in row] for row in rows)
    elif file.suffix.lower() == '.xlsx':
        wb = openpyxl.load_workbook(file)
        for ws in wb.worksheets:
            for row in ws.iter_rows():
                for cell in row:
                    if isinstance(cell.value, str) and cell.data_type != 'f':
                        cell.value = sanitise(cell.value)
        wb.properties.creator = 'Geospatial Automation Portfolio'
        wb.properties.lastModifiedBy = 'Portfolio'
        wb.save(target)
    print('Prepared:', new_name)
print('REPORT PREPARATION COMPLETE')
print('Original reports unchanged.')
print('Output:', destination)
