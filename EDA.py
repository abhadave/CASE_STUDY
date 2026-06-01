import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

'''CLEANING THE DATASET'''

df = pd.read_csv('data.csv',encoding='utf-8')

# summary info about dataset
# print(df.info())

df.columns = df.columns.str.strip().str.lower().str.replace(' ' ,'_')
df = df.drop_duplicates()

# print(df.isnull().sum()) 
'''- No missing values in the dataset'''

# numerical columns cleaning
df['price'] = df['price'].astype(str).str.replace(",","").astype(float)
df['area'] = df['area'].astype(str).str.replace(",","").astype(int)
df['rate_per_sqft'] = df['rate_per_sqft'].astype(str).str.replace(",","").astype(int)

# categorical columns cleaning
df['status'] = df['status'].str.strip().str.lower().str.replace(" ","_")
df['rera_approval'] = df['rera_approval'].str.strip().str.lower().str.replace(" ","_").map({'approved_by_rera': True, 'not_approved_by_rera': False})
df['flat_type'] = df['flat_type'].str.strip().str.lower()

# print(df.info())

'''TO GET THE COUNT OF UNIQUE COMPANIES''' 
# df['company_name'] = df['company_name'].str.strip().str.lower().str.replace(' ' ,'_', regex=False)

# print(df['company_name'].nunique()) - 258

'''-----------------QUESTIONS-----------------'''


# Question 1 :Which is the costliest flat in the dataset?

# costliest_flat = df.loc[df['price'].idxmax()]
# print(f"The costliest flat is a {costliest_flat['bhk_count']} BHK flat located in {costliest_flat['locality']} priced at {costliest_flat['price']/10000000} crores in {costliest_flat['society']} society.")

#  Question 2 : Which locality has the highest average price?

# highest_avg_price_loclity = df.groupby('locality')['price'].mean().idxmax()
# print(f'The locality with the highest average price is {highest_avg_price_loclity}.')

# Question 3 : Which locality has the highest rate per square foot?

# highest_rate_per_sq_foot_locality = df.groupby('locality')['rate_per_sqft'].mean().idxmax()
# print(f'the locality with the highest rate per sqft is {highest_rate_per_sq_foot_locality}')

# Question 4 : Do ready-to-move properties cost more than under-construction properties?

# ready_to_move_avg_price = df[df['status'] == 'ready_to_move']['price'].mean()

# under_construction_avg_price = df[df['status'] == 'under_construction']['price'].mean()

# if ready_to_move_avg_price > under_construction_avg_price:
#     print(f'Ready to move properties cost more than under construction properties.')

# else:
#     print(f'Under Construction properties cost more than the ready to move properties.')

# Question 5 : How does RERA approval influence property pricing?

# rera_avg_price = df[df['rera_approval'] == True]['price'].mean()
# not_rera_avg_price = df[df['rera_approval'] == False]['price'].mean()

# print(f'Average price of RERA-approved properties: {rera_avg_price/10000000:.2f} crores')
# print(f'Average price of non-RERA-approved properties: {not_rera_avg_price/10000000:.2f} crores')

# difference = abs(rera_avg_price - not_rera_avg_price)
# print(f'Price difference: {difference/10000000:.2f} crores')

# if rera_avg_price > not_rera_avg_price:
#     print(f'RERA-approved properties are costlier by {difference/10000000:.2f} Cr on average.')
# else:
#     print(f'Non-RERA-approved properties are costlier by {difference/10000000:.2f} Cr on average.')

# Question 6 : How does area impact price?

# sns.scatterplot(x= 'area',y= 'price',data =df)
# plt.xlabel('Area (sqft)')
# plt.ylabel('Price')
# plt.title('Area vs Property Price')
# plt.show()

# Question 7 : Which BHK configuration is most expensive based on per sqft rate?

# expensive_bhk_configuration = df.groupby('bhk_count')['rate_per_sqft'].mean().idxmax() 
# print(f'Expensive BHK configuration based on average rate per sqft is {expensive_bhk_configuration} BHK')

#  Question 8 : Which property types command the highest average selling price?
# avg_price_by_flat_type = df.groupby('flat_type')['price'].mean().sort_values(ascending=False)
# print(f'average selling price by flat type :\n')

# for flat_type,price in avg_price_by_flat_type.items():
#     print(f'{flat_type} : {price/10000000:.2f} crores')

# most_expensive_flat_type = avg_price_by_flat_type.idxmax()
# most_expensive_price = avg_price_by_flat_type.max()
# print(f'\nThe most expensive flat type is {most_expensive_flat_type} with an average price of {most_expensive_price/10000000:.2f} crores.')


# Question 9 : Which company has the most listings in the dataset?
# most_listings_company = df.groupby('company_name').size().idxmax()
# print(f'The company with the most listings in the dataset is {most_listings_company}')

# Or using value_counts

# most_listings_company = df['company_name'].value_counts().idxmax()
# print(f'The company with the most listings in the dataset is {most_listings_company}')

# Question 10 : What is the distribution of prices in the dataset?
# sns.histplot(df['price'], bins=30)
# plt.xlabel('Price')
# plt.ylabel('Frequency')
# plt.title('Distribution of Property Prices')
# plt.show()

# Question 11 : Which builders position themselves in the premium housing segment?

# company_pricing = (
#     df.groupby('company_name')['rate_per_sqft']
#     .mean()
#     .sort_values(ascending=False)
# )

# print(company_pricing.head(10))

# Question 12 : Are larger homes more expensive per sqft?

# sns.scatterplot(x='area', y='rate_per_sqft', data=df)

# plt.title('Area vs Rate per Sqft')
# plt.xlabel('Area (sqft)')
# plt.ylabel('Rate per Sqft')
# plt.show()

# correlation = df['area'].corr(df['rate_per_sqft'])

# print(f'Correlation between area and rate per sqft: {correlation:.2f}')


# Question 13 : What is the price difference between ready-to-move and under-construction properties?

# ready_to_move_avg_price = df[df['status'] == 'ready_to_move' ]['price'].mean()
# under_construction_avg_price = df[df['status'] == 'under_construction' ]['price'].mean()

# price_difference = ready_to_move_avg_price - under_construction_avg_price
# print(f'the price between the ready to move and under construction properties is {price_difference/10000000:.2f} crores')

#Question 14 : How does pricing vary across different BHK configurations?

# avg_price_by_bhk = df.groupby('bhk_count')['price'].mean().sort_index()
# for bhk,price in avg_price_by_bhk.items():
#     print(f'{bhk} BHK : {price/10000000:.2f} crores')

# Question 15 : Which are the top 10 most expensive localities in Gurgaon?

avg_price_by_locality = df.groupby('locality')['price'].mean().sort_values(ascending=False).head(10)/10000000

plt.barh(avg_price_by_locality.index, avg_price_by_locality.values, color='red', label='sales 2026')
plt.title('Top 10 Most Expensive Localities in Gurgaon')
plt.xlabel('Average Price (Crores)')
plt.ylabel('Locality')

plt.legend()
plt.show()
