import pandas as pd
from models.db_models import engine

def load_tables(Dataframes : dict[str : pd.DataFrame]):

    for df_name , df in Dataframes.items():

        mode : str = "append" if df_name in {"customers","products","orders"} else "replace"

        try:
            df.to_sql(name=df_name,con=engine,if_exists = mode , index=False)
        except Exception as e:
            raise RuntimeError(f"an error has occured {e}")
