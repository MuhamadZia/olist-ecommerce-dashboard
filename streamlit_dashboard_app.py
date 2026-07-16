import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
from wordcloud import WordCloud

# load helper function
from customer_domicilies import get_customer_city_ranking, get_customer_state_ranking
from best_and_worst_product_categories import ProductCategoryRanking
from product_category_review import ProductCategoryReview
from helper_function import translate_samples

# set style
sns.set(style='dark')

# load cleaned dataset
# NOTE: taruh file-file csv berikut di dalam folder "dataset/" yang sejajar
# dengan file app.py ini.
customers_df = pd.read_csv('dataset/customers_cleaned_dataset.csv')
order_items_df = pd.read_csv('dataset/order_items_purchase_time_dataset.csv')
products_df = pd.read_csv('dataset/products_cleaned_dataset.csv')
order_reviews_df = pd.read_csv('dataset/order_reviews_cleaned_dataset.csv')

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

st.subheader('Customer Reviews')

st.write('''
  Customer reviews menggunakan skewness untuk melihat kecenderungan reviews ke dalam kategori positif, negatif, atau netral jika data cukup.
  Word cloud menggunakan samples karena comment perlu diterjemahkan ke bahasa inggris. Agar samples bisa menggambarkan populasi, jumlah samples dicari dengan Rumus Slovin.
  Hasil word cloud bisa beragam karena samples diambil secara random.
''')


def convert_skew_to_status(skew):
    if pd.isna(skew):
        return 'Tidak Cukup Data'

    if skew < 0:
        status_sentimen = "Cenderung Positif"
    elif skew > 0:
        status_sentimen = "Cenderung Negatif"
    else:
        status_sentimen = "Simetris / Netral"

    return status_sentimen


def plot_wordcloud(words: str, colormap: str):
    wordcloud = WordCloud(
        width=800, height=400, max_font_size=160, margin=0,
        background_color="white", colormap=colormap
    ).generate(words)
    fig, ax = plt.subplots()
    ax.imshow(wordcloud, interpolation='bilinear')
    ax.axis('off')
    ax.margins(x=0, y=0)
    st.pyplot(fig)


st.markdown(f"#### Best Seller: {best_seller}")

st.metric(
    f"Skewness Rating ({convert_skew_to_status(best_seller_tendency)})",
    format="%.2f",
    value=(best_seller_tendency)
)

col1, col2 = st.columns(2)
positive_reviews_best_sellers_en = translate_samples(positive_reviews_best_sellers)
negative_reviews_best_sellers_en = translate_samples(negative_reviews_best_sellers)

with col1:
    st.markdown('##### Positive Reviews')

    words = ' '.join(positive_reviews_best_sellers_en)
    plot_wordcloud(words, 'Greens')

with col2:
    st.markdown('##### Negative Reviews')

    words = ' '.join(negative_reviews_best_sellers_en)
    plot_wordcloud(words, 'Reds')

st.markdown(f"#### Worst Seller: {worst_seller}")

st.metric(
    f"Skewness Rating ({convert_skew_to_status(worst_seller_tendency)})",
    format="%.2f",
    value=(worst_seller_tendency)
)

col3, col4 = st.columns(2)
positive_reviews_worst_sellers_en = translate_samples(positive_reviews_worst_sellers)
negative_reviews_worst_sellers_en = translate_samples(negative_reviews_worst_sellers)

with col3:
    st.markdown('##### Positive Reviews')

    words = ' '.join(positive_reviews_worst_sellers_en)
    plot_wordcloud(words, 'Greens')

with col4:
    st.markdown('##### Negative Reviews')

    words = ' '.join(negative_reviews_worst_sellers_en)
    plot_wordcloud(words, 'Reds')

st.caption('Copyright © Zia Pratama 2026')
