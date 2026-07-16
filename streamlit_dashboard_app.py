import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
from wordcloud import WordCloud
import geobr
import geopandas as gpd

# load helper function
from customer_domicilies import get_customer_city_ranking, get_customer_state_ranking
from best_and_worst_product_categories import ProductCategoryRanking
from product_category_review import ProductCategoryReview
from helper_function import translate_samples
from product_category_geoloc import ProductCategoryGeoloc

# set style
sns.set(style='dark')

# load cleaned dataset
# NOTE: taruh file-file csv berikut di dalam folder "dataset/" yang sejajar
# dengan file app.py ini.
customers_df = pd.read_csv('dataset/customers_cleaned_dataset.csv')
order_items_df = pd.read_csv('dataset/order_items_purchase_time_dataset.csv')
products_df = pd.read_csv('dataset/products_cleaned_dataset.csv')
order_reviews_df = pd.read_csv('dataset/order_reviews_cleaned_dataset.csv')
orders_df = pd.read_csv('dataset/orders_cleaned_dataset.csv')
geolocation_cleaned_df = pd.read_csv('dataset/geolocation_cleaned_dataset.csv')


# set filter
min_date = order_items_df['order_purchase_timestamp'].min()
max_date = order_items_df['order_purchase_timestamp'].max()

with st.sidebar:
    # Menambahkan logo perusahaan
    # st.image("https://github.com/dicodingacademy/assets/raw/main/logo.png")

    # Mengambil start_date & end_date dari date_input
    start_date, end_date = st.date_input(
        label='Rentang Waktu', min_value=min_date,
        max_value=max_date,
        value=[min_date, max_date]
    )

order_items_filtered_df = order_items_df.loc[
    (order_items_df["order_purchase_timestamp"] >= str(start_date)) &
    (order_items_df["order_purchase_timestamp"] <= str(end_date))
]

# load class
product_category_ranking = ProductCategoryRanking(order_items_filtered_df, products_df)
product_category_review = ProductCategoryReview(order_items_filtered_df, products_df, order_reviews_df)
product_category_geoloc = ProductCategoryGeoloc(order_items_filtered_df, products_df, customers_df, geolocation_cleaned_df, orders_df)

# create dataframe
product_category_ranking_df = product_category_ranking.get_product_category_orders()
best_seller = product_category_ranking.get_best_seller()
worst_seller = product_category_ranking.get_worst_seller()

city_ranking_df = get_customer_city_ranking(customers_df)
state_ranking_df = get_customer_state_ranking(customers_df)

best_seller_tendency, worst_seller_tendency = product_category_review.get_reviews_tendency(best_seller, worst_seller)
positive_reviews_best_sellers, negative_reviews_best_sellers = product_category_review.split_reviews_by_centiment('best_seller')
positive_reviews_worst_sellers, negative_reviews_worst_sellers = product_category_review.split_reviews_by_centiment('worst_seller')

# start set plotting
st.header('Olist E-commerce Dashboard :sparkles:')

st.subheader('Best and Worst Product Categories')

fig, ax = plt.subplots(nrows=2, ncols=1, figsize=(15, 25))

best_seller_pc_plt = sns.barplot(
    x='order_item_id',
    y='product_category_name',
    data=product_category_ranking_df.head(5),
    color="lightgray",
    ax=ax[0]
)

best_seller_pc_plt.patches[0].set_facecolor('blue')
best_seller_pc_plt.patches[0].set_edgecolor('blue')

worst_seller_pc_plt = sns.barplot(
    x='order_item_id',
    y='product_category_name',
    data=product_category_ranking_df.sort_values(by='order_item_id').head(5),
    color="lightgray",
    ax=ax[1]
)

worst_seller_pc_plt.patches[0].set_facecolor('red')
worst_seller_pc_plt.patches[0].set_edgecolor('red')

ax[0].set_title('Best Seller', fontsize=40)
ax[0].set_ylabel(None)
ax[0].set_xlabel(None)
ax[0].tick_params(axis='x', labelsize=35)
ax[0].tick_params(axis='y', labelsize=30)

ax[1].set_title('Worst Seller', fontsize=40)
ax[1].set_ylabel(None)
ax[1].set_xlabel('Number of Orders', fontsize=30)
ax[1].tick_params(axis='x', labelsize=35)
ax[1].tick_params(axis='y', labelsize=30)
st.pyplot(fig)

st.subheader('Customer Demographics')

fig, ax = plt.subplots(nrows=2, ncols=1, figsize=(15, 25))

city_ranking_plt = sns.barplot(
    x='customer_city',
    y='count',
    data=city_ranking_df.head(5),
    color="lightgray",
    ax=ax[0]
)

city_ranking_plt.patches[0].set_facecolor('blue')
city_ranking_plt.patches[0].set_edgecolor('blue')

state_ranking_plt = sns.barplot(
    x='customer_state',
    y='count',
    data=state_ranking_df.head(5),
    color="lightgray",
    ax=ax[1]
)

state_ranking_plt.patches[0].set_facecolor('blue')
state_ranking_plt.patches[0].set_edgecolor('blue')

ax[0].set_title('City Ranking', fontsize=35)
ax[0].set_xlabel(None)
ax[0].set_ylabel('Count', fontsize=25)
ax[0].tick_params(axis='x', labelsize=30, labelrotation=15)
ax[0].tick_params(axis='y', labelsize=25)

ax[1].set_title('State Ranking', fontsize=35)
ax[1].set_xlabel(None)
ax[1].set_ylabel('Count', fontsize=25)
ax[1].tick_params(axis='x', labelsize=30)
ax[1].tick_params(axis='y', labelsize=25)

st.pyplot(fig)

st.subheader('Distribution Product Categories In States')
# Ambil peta resmi brazil level negara bagian
year_end_str = end_date.year
brazil_map = geobr.read_state(year=year_end_str)

# Gabungkan peta dan hasil analisis data
product_category_state_df = product_category_geoloc.get_best_seller_per_state()
product_category_state_map = brazil_map.merge(product_category_state_df, left_on='abbrev_state', right_on='customer_state')

# plot
fig, ax = plt.subplots(figsize=(12,10))

brazil_map.plot(ax=ax, color='lightgray')

product_category_state_map.plot(
    ax=ax,
    column='product_category_name',
    categorical=True, 
    legend=True,
    cmap='Set2', # Palet warna soft yang kontras
    linewidth=0.8,
    edgecolor='#4d4d4d',
    legend_kwds={'title': "Kategori Terlaris per State", 'loc': 'lower left', 'fontsize': 10}
)

# Menambahkan kode state di atas peta
for idx, row in brazil_map.iterrows():
  # hitung titik koordinat tengah
  centroid = row['geometry'].centroid

  # ambil kode state
  state_code = row['abbrev_state']

  # Tulis teks di atas peta menggunakan koordinat centroid
  ax.annotate(
      text=state_code, 
      xy=(centroid.x, centroid.y), 
      horizontalalignment='center', 
      verticalalignment='center',
      fontsize=9, 
      fontweight='bold',
      color='#333333' # Warna teks abu-abu gelap agar kontras
  )  

# Kustomisasi tampilan teks dan layout grid peta
plt.title("Tren Geografis: Kategori Produk Paling Dominan di Brazil", fontsize=14, fontweight='bold', pad=20)
ax.axis('off') 

plt.tight_layout()

st.pyplot(fig)

# distribusi product category in states
product_category_distribution_df = product_category_geoloc.get_top_distribution(10)

fig, ax = plt.subplots(figsize=(12,10))

sns.barplot(
    y=product_category_distribution_df.index,
    x=product_category_distribution_df.values,
    color='lightgray'
)

ax.patches[0].set_facecolor('blue')
ax.patches[0].set_edgecolor('blue')

ax.set_title(f'Distribution Percentage', fontsize=35)
ax.set_ylabel('Product Category', fontsize=25)
ax.set_xlabel('Percent (%)', fontsize=25)
ax.tick_params(axis='x', labelsize=30)
ax.tick_params(axis='y', labelsize=25)

st.pyplot(fig)

st.caption('Copyright © Zia Pratama 2026')
