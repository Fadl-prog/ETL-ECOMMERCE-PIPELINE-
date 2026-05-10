import pandas as pd



def transform_data(Dataframes : dict[str,pd.DataFrame]) -> dict[str,pd.DataFrame] :

    result = dict()
    total_price_per_category = pd.DataFrame()
    products_per_customer = pd.DataFrame()
    customer_per_product = pd.DataFrame()
    # loop over dataframes in the dictionnary extracted

    for df_name , df in Dataframes.items():

        #general transformations shared between all dataframes

        df = df.drop_duplicates()

        #transformations specific for the customers table

        if df_name == "customers":

            #formalisation du nom , email , city 
            df["name"] = df["name"].str.strip().str.capitalize()
            df["email"] = df["email"].str.strip().str.lower()
            df["city"] = df["city"].str.lower().str.capitalize()
            
            #extraction du nom et nom de famille
            df["first_name"] = df["name"].str.split(" ").str[0]
            df["family_name"] = df["name"].str.split(" ").str[1]
            
            #verification de la colonne email

            email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]'
            df = df[df['email'].str.contains(email_pattern,na=False,regex=True)].copy()

        #transformations specific to the products table

        elif df_name == "products":

            df = df.fillna({"stock":0 , })
            #enlever les valeurs aberrantes

            df = df[(df['price'] > 0) & (df['stock'] > 0)]

            #formaliser le nom , category
            
            df["name"] = df["name"].str.strip()
            df["category"] = df["name"].str.lower().str.strip().str.capitalize()
            df["total_price"] = df["price"]*df["stock"]
            
            #categorisation par prix
            
            def price_category(price : int)->str:
                if(price > 2000):
                    return "produit de premiere classe"
                elif(price < 1000):
                    return "produit de troisieme classe"
                elif(price <= 2000):
                    return "produit de deuxieme classe"
            
            df["category_price"] = df['total_price'].apply(price_category)
            
            #aggregation tables and data

            total_price_per_category = (df.groupby("category")["total_price"].sum().reset_index())

        elif df_name == "orders":


            #aggregation tables again
            
            products_per_customer = df.groupby("customer_id")["product_id"].count().reset_index()
            customer_per_product = df.groupby("product_id")["customer_id"].count().reset_index()

            #extracting on date

            df['order_date'] = pd.to_datetime(df['order_date'])
            df['order_month'] = df['order_date'].dt.month
            df['order_year'] = df['order_date'].dt.year

        result[df_name] = df

    result['products_per_customer'] = products_per_customer
    result['customer_per_product'] = customer_per_product
    result['total_price_per_category'] = total_price_per_category

    return result
