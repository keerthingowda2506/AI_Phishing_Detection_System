
import pandas as pd

file_path = "dataset/Mapping_File.xlsx"

try:
    # Read all Excel sheet names
    excel_file = pd.ExcelFile(file_path)

    print("\nAVAILABLE SHEETS:")
    print(excel_file.sheet_names)

    # Read the first sheet
    data = pd.read_excel(file_path, sheet_name=0)

    print("\nDATASET SUCCESSFULLY LOADED!")

    print("\nCOLUMN NAMES:")
    print(data.columns.tolist())

    print("\nFIRST 10 ROWS:")
    print(data.head(10).to_string())

    print("\nDATASET SIZE:")
    print(data.shape)

    print("\nDATASET INFORMATION:")
    data.info()

    print("\nUNIQUE VALUES IN EACH COLUMN:")
    for column in data.columns:
        print(f"\n{column}:")
        print(data[column].value_counts().head(10))

except Exception as error:
    print("ERROR:", error)
