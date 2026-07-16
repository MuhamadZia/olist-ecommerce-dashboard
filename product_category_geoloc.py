import pandas as pd
import numpy as np

class ProductCategoryGeoloc:
  def __init__(
      self, 
      order_items_df:pd.DataFrame, 
      products_df:pd.DataFrame, 
      customers_df:pd.DataFrame,
      geolocation_df:pd.DataFrame,
      orders_df:pd.DataFrame
      ):
    self.order_items_df = order_items_df
    self.products_df = products_df
    self.customers_df = customers_df
    self.geolocation_df = geolocation_df
    self.orders_df = orders_df
  
  def get_best_seller_per_state(self):
    '''
    mendapatkan kategori produk yang paling banyak terjual per state
    '''
    # merge products and order items
    order_items_products_df = pd.merge(
        self.order_items_df,
        self.products_df[['product_id','product_category_name']],
        left_on='product_id',
        right_on='product_id',
    )

    # merge products-order items and orders
    order_details_df = pd.merge(
        order_items_products_df[['order_id','order_item_id','product_category_name']],
        self.orders_df[['order_id','customer_id']],
        left_on='order_id',
        right_on='order_id'
    )

    # groupby by customer_id and product_category_name
    order_details_grouped_df = order_details_df.groupby(['customer_id','product_category_name']).agg({'order_item_id': 'count'}).reset_index()

    # ubah nama order_item_id menjadi count_product_category
    order_details_grouped_df = order_details_grouped_df.rename(columns={'order_item_id': 'count_product_category'})

    # merge customer and geolocation
    customer_geolocation_df = pd.merge(
        self.customers_df,
        self.geolocation_df[['geolocation_zip_code_prefix', 'geolocation_lat', 'geolocation_lng']],
        left_on='customer_zip_code_prefix',
        right_on='geolocation_zip_code_prefix'
    )

    # merge order details grouped and customer geolocation
    order_details_geolocation_df = pd.merge(
        order_details_grouped_df,
        customer_geolocation_df[['customer_id', 'geolocation_lat', 'geolocation_lng', 'customer_city', 'customer_state']],
        left_on='customer_id',
        right_on='customer_id'
    )

    # menghitung kategori produk teralis per state
    product_category_state_df = order_details_geolocation_df.groupby(['product_category_name','customer_state']).agg({'count_product_category': 'sum'}).reset_index()

    # ambil product_category_name dengan jumlah order_item_id terbanyak untuk setiap state
    self.product_category_state_df = product_category_state_df.loc[product_category_state_df.groupby('customer_state')['count_product_category'].idxmax()]

    return self.product_category_state_df
  
  def get_top_distribution(self, head:int):
    n_customer_state = self.product_category_state_df['customer_state'].nunique()

    product_category_distribution_df = self.product_category_state_df.groupby('product_category_name')['customer_state'].count()\
    .apply(lambda x: np.around(x/n_customer_state*100,2)).sort_values(ascending=False)
        
    return product_category_distribution_df.head(head)