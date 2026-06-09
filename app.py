
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title='Global Superstore Dashboard', layout='wide')
st.title('📊 Global Superstore Business Dashboard')
st.markdown('Interactive dashboard for sales, profit, customers, and segment-wise performance.')

@st.cache_data
def load_data():
    url = 'https://raw.githubusercontent.com/yannie28/Global-Superstore/master/Global_Superstore%28CSV%29.csv'
    try:
        df = pd.read_csv(url, encoding='latin1')
    except Exception:
        df = pd.read_csv('Global_Superstore.csv', encoding='latin1')
    df.columns = df.columns.str.strip()
    for col in ['Sales', 'Profit', 'Quantity', 'Discount']:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
    if 'Order Date' in df.columns:
        df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce')
    return df.dropna(subset=['Sales', 'Profit'])

df = load_data()

st.sidebar.header('Filters')
region = st.sidebar.multiselect('Region', sorted(df['Region'].dropna().unique()), default=sorted(df['Region'].dropna().unique()))
category = st.sidebar.multiselect('Category', sorted(df['Category'].dropna().unique()), default=sorted(df['Category'].dropna().unique()))
subcat_options = sorted(df[df['Category'].isin(category)]['Sub-Category'].dropna().unique())
subcategory = st.sidebar.multiselect('Sub-Category', subcat_options, default=subcat_options)
filtered = df[(df['Region'].isin(region)) & (df['Category'].isin(category)) & (df['Sub-Category'].isin(subcategory))]

col1, col2, col3, col4 = st.columns(4)
col1.metric('Total Sales', f"${filtered['Sales'].sum():,.0f}")
col2.metric('Total Profit', f"${filtered['Profit'].sum():,.0f}")
col3.metric('Total Orders', f"{filtered['Order ID'].nunique():,}" if 'Order ID' in filtered.columns else f"{len(filtered):,}")
col4.metric('Customers', f"{filtered['Customer Name'].nunique():,}" if 'Customer Name' in filtered.columns else 'N/A')
st.divider()

c1, c2 = st.columns(2)
with c1:
    sales_cat = filtered.groupby('Category', as_index=False)['Sales'].sum().sort_values('Sales', ascending=False)
    st.plotly_chart(px.bar(sales_cat, x='Category', y='Sales', title='Sales by Category', text_auto='.2s'), use_container_width=True)
with c2:
    profit_region = filtered.groupby('Region', as_index=False)['Profit'].sum().sort_values('Profit', ascending=False)
    st.plotly_chart(px.bar(profit_region, x='Region', y='Profit', title='Profit by Region', text_auto='.2s'), use_container_width=True)

c3, c4 = st.columns(2)
with c3:
    if 'Customer Name' in filtered.columns:
        top_customers = filtered.groupby('Customer Name', as_index=False)['Sales'].sum().sort_values('Sales', ascending=False).head(5)
        st.plotly_chart(px.bar(top_customers, x='Sales', y='Customer Name', orientation='h', title='Top 5 Customers by Sales', text_auto='.2s'), use_container_width=True)
with c4:
    if 'Segment' in filtered.columns:
        seg = filtered.groupby('Segment', as_index=False)[['Sales','Profit']].sum()
        st.plotly_chart(px.bar(seg, x='Segment', y=['Sales','Profit'], barmode='group', title='Sales and Profit by Segment'), use_container_width=True)

if 'Order Date' in filtered.columns:
    st.subheader('Monthly Sales Trend')
    monthly = filtered.dropna(subset=['Order Date']).set_index('Order Date').resample('M')['Sales'].sum().reset_index()
    st.plotly_chart(px.line(monthly, x='Order Date', y='Sales', title='Monthly Sales Trend'), use_container_width=True)

st.subheader('Filtered Data Preview')
st.dataframe(filtered.head(100), use_container_width=True)
