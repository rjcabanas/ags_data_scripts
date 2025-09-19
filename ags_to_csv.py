from python_ags4 import AGS4

example_ags_file = "./DLR_Woolwich.ags"
output_folder = "./output_folder"
tables, headings = AGS4.AGS4_to_dataframe(example_ags_file)

def create_csv_files(ags_data: dict, output_folder: str):

    for filename, data in ags_data.items():
        try:
            data.to_csv(f"{output_folder}/{filename}.csv", index=False)
        except IOError as e:
            print(f"Error writing to file {filename}: {e}")

create_csv_files(tables, output_folder)