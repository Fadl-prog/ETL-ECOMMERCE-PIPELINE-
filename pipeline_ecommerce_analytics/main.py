from pipeline.extract import extract_multiple_csv
from pipeline.transform import transform_data
from pipeline.load import load_tables

def pipeline():
    df_dict = extract_multiple_csv(r"C:\Users\USER5\Desktop\PYTHON PROJECTS\MINI_PROJECTS_SQLALCHEMY\pipeline_ecommerce_analytics\data\customers.csv",
                                   r"C:\Users\USER5\Desktop\PYTHON PROJECTS\MINI_PROJECTS_SQLALCHEMY\pipeline_ecommerce_analytics\data\products.csv",
                                   r"C:\Users\USER5\Desktop\PYTHON PROJECTS\MINI_PROJECTS_SQLALCHEMY\pipeline_ecommerce_analytics\data\orders.csv")
    df_dict_transformed = transform_data(df_dict)
    load_tables(df_dict_transformed)

if __name__ == "__main__" :
    pipeline()