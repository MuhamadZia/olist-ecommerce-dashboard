import pandas as pd


class ProductCategoryReview:
    def __init__(self, order_items_df: pd.DataFrame, products_df: pd.DataFrame,
                 order_reviews_df: pd.DataFrame):
        self.order_items_df = order_items_df
        self.products_df = products_df
        self.order_reviews_df = order_reviews_df

    def get_reviews_tendency(self, product_category_best_seller: str,
                              product_category_worst_seller: str):
        '''
        mendapatkan review tendency dari tiap kategori produk

        noted:
          - return best dan worst seller
          - return nan artinya data belum cukup untuk dicari tendency-nya
        '''
        order_items_with_category_df = pd.merge(
            self.order_items_df,
            self.products_df[['product_id', 'product_category_name']],
            left_on='product_id',
            right_on='product_id',
        )

        order_items_selected_categories_df = order_items_with_category_df.loc[
            order_items_with_category_df['product_category_name'].isin(
                [product_category_best_seller, product_category_worst_seller]
            )
        ]

        # order id
        order_id_best_seller = order_items_selected_categories_df.loc[
            order_items_selected_categories_df['product_category_name'] == product_category_best_seller
        ]['order_id'].unique()

        order_id_worst_seller = order_items_selected_categories_df.loc[
            order_items_selected_categories_df['product_category_name'] == product_category_worst_seller
        ]['order_id'].unique()

        # filter
        self.order_reviews_best_seller_df = self.order_reviews_df.loc[
            self.order_reviews_df['order_id'].isin(order_id_best_seller)
        ]

        self.order_reviews_worst_seller_df = self.order_reviews_df.loc[
            self.order_reviews_df['order_id'].isin(order_id_worst_seller)
        ]

        return (
            self.order_reviews_best_seller_df['review_score'].skew(),
            self.order_reviews_worst_seller_df['review_score'].skew(),
        )

    def split_reviews_by_centiment(self, type_seller: str, boundary_score=3):
        '''
        memisahkan reviews positive dan negative berdasarkan score reviewnya

        noted:
          - type_seller = 'best_seller' atau 'worst_seller'
          - return positive dan negative reviews comment message
          - return none artinya type seller tidak valid
        '''
        if type_seller == 'best_seller':
            positive_reviews_series = self.order_reviews_best_seller_df.loc[
                self.order_reviews_best_seller_df['review_score'] > boundary_score
            ]['review_comment_message']
            negative_reviews_series = self.order_reviews_best_seller_df.loc[
                self.order_reviews_best_seller_df['review_score'] <= boundary_score
            ]['review_comment_message']

            return positive_reviews_series, negative_reviews_series

        if type_seller == 'worst_seller':
            positive_reviews_series = self.order_reviews_worst_seller_df.loc[
                self.order_reviews_worst_seller_df['review_score'] > boundary_score
            ]['review_comment_message']
            negative_reviews_series = self.order_reviews_worst_seller_df.loc[
                self.order_reviews_worst_seller_df['review_score'] <= boundary_score
            ]['review_comment_message']

            return positive_reviews_series, negative_reviews_series

        return None, None
