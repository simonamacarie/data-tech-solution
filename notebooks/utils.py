import pandas as pd
import matplotlib.pyplot as plt

def _dtype_map(d):
    m = {
        "int": "int64",
        "integer": "int64",
        "float": "float64",
        "double": "float64",
        "str": "object",
        "string": "object",
        "bool": "bool",
        "boolean": "bool",
        "datetime": "datetime64[ns]",
    }
    return m.get(str(d).lower(), None)


def import_data_from_csv(filepath):
    
    # default_dtypes = {
    #     "permit_id": "int64",
    #     "organisation_id": "int64",
    #     "project_id": "int64",
    #     "permit_template_id": "int64",
    #     "permit_status": "object",
    #     "requested_by": "object",
    #     "approved_by": "object",
    #     "cancelled_by": "object"
    # }
    
    # Import the data by chunks to avoid memory issues.
    chunks = pd.read_csv(
        filepath,
        sep=",",
        parse_dates=[
            "starts_on",
            "ends_on",
            "created_on",
            "modified_on",
        ],
        chunksize=1000,
        engine="c"
    )

    # Iterate through the chunks and aggregate them into a single DataFrame.
    aggregated_chunks = []
    for chunk in chunks:
        aggregated_chunks.append(chunk)

    result = pd.concat(aggregated_chunks, ignore_index=True)
    return result


def validate_data():
    # Placeholder for data validation function.
    # Load parameters from YAML file.
    # with open(PARAMS_FILEPATH, 'r') as file:
    #     schema = yaml.safe_load(file)
    # print("Parameters loaded:")
    # print(schema)

    # df_schema = pa.DataFrameSchema(
    #     columns=schema['columns'][0],
    #     strict=schema.get('strict', True))
    pass



#TODO: Implement this function
def plot_time_to_create_permit(dummy_permit_logs):
    # # Find the time it takes for a permit to be created from starts_on
    # dummy_permit_logs['starts_on'] = pd.to_datetime(dummy_permit_logs['starts_on'], errors='coerce')
    # dummy_permit_logs['created_on'] = pd.to_datetime(dummy_permit_logs['created_on'], errors='coerce')
    # dummy_permit_logs['time_to_create_minutes'] = (dummy_permit_logs['created_on'] - dummy_permit_logs['starts_on']).dt.total_seconds()
    # print("\nTime to Create Statistics:")
    # print(dummy_permit_logs['time_to_create_minutes'])
    pass