import pandas as pd


class ProductCategoryRanking:
    def __init__(self, order_items_df: pd.DataFrame, products_df: pd.DataFrame):
        self.order_items_df = order_items_df
        self.products_df = products_df

    def get_product_category_orders(self):
        '''
        mendapatkan jumlah order tiap kategori produk
        '''
        order_items_count_df = self.order_items_df.groupby(['product_id']).agg(
            {'order_item_id': 'count'}
        ).reset_index()

        product_orders_count_df = pd.merge(
            self.products_df, order_items_count_df,
            left_on='product_id', right_on='product_id'
        )

        self.product_category_orders_df = product_orders_count_df.groupby(
            ['product_category_name']
        ).agg({'order_item_id': 'sum'}).sort_values(
            by='order_item_id', ascending=False
        ).reset_index()

        return self.product_category_orders_df

    def get_best_seller(self):
        '''
        mendapatkan kategori produk yang paling banyak terjual

        noted: perlu run method get_product_category_orders terlebih dahulu
        '''
        return self.product_category_orders_df['product_category_name'][0]

    def get_worst_seller(self):
        '''
        medapatkan kategori produk yang paling sedikit terjual

        noted: perlu run method get_product_category_orders terlebih dahulu
        '''
        return self.product_category_orders_df.sort_values(
            by='order_item_id'
        )['product_category_name'].iloc[0]
