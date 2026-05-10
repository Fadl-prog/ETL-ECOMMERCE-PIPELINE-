import pandas as pd
import os

def extract_multiple_csv(*paths : str)->dict:

    #dict that will contain the dataframes 
    df_dict = {}

    #loop over the paths in argument
    for path in paths:

        #raise error if file not found
        if not(os.path.exists(path)):
            raise FileNotFoundError("the file was not found")
        
        #raise error is file is not a ".csv" file
        _,extension = os.path.splitext(path)
        if extension != ".csv":
            raise ValueError("the extension can't be something else but .csv")
        
        #extract the name of the csv from the path and add the dataframe to the dict
        file_name : str = os.path.basename(path).split('.')[0]
        df_dict[file_name] = pd.read_csv(path)
    
    return df_dict