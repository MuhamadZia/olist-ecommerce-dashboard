import pandas as pd


def get_customer_city_ranking(customers_df: pd.DataFrame):
    return customers_df['customer_city'].value_counts().reset_index()


def get_customer_state_ranking(customers_df: pd.DataFrame):
    return customers_df['customer_state'].value_counts().reset_index()
