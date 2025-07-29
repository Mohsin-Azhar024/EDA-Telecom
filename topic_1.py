print("Exploratory Data Analysis using Python, from Kaggle Topic 1 (First Article)")

import pandas as pd
import numpy as np
from matplotlib import pyplot as plt
import seaborn as sns

df = pd.read_csv("csv/telecom_churn.csv")

# print(df.columns)
# print(df.shape)

# print(df)
# print(df.head())
# print(df.tail())
# print(df.info())
# print(df.describe())
# print(df.describe(include=['bool', 'object']))          # Now it describe only bool values and string values

# df['churn'] = df["churn"].astype("int64")
# print(df.head())

# print(df["churn"].value_counts())                       # Give raw counting of values
# print(df["churn"].value_counts(normalize=True))         # Give percentage in float values of values appears rather than raw counting

# print(df.sort_values(by='total intl minutes', ascending=True).head())                   # For sorting using specific value
# print(df.sort_values(by=['total intl minutes','area code'], ascending=False).tail())


# print(df['churn'].mean())
# print(df['churn'].median())
# print(df['churn'].mode())
# print(df[df['churn'] == 1])               # for getting records based on condition where churn is True or 1 
# print(df[df['churn'] == 1].select_dtypes(include='number').mean())            # get mean of all numeric values where churn is 1 
# print(df[df['churn'] == 1]['total intl minutes'].mean())            # for getting mean of specific column based on condition


# print(df[df['churn'] == 1]['total intl minutes'])               # for getting the total minutes of only those who are churned (1 or True)
                                                                # we get the second column on based of first condition


        # For apply multi condition

# max_call = df[(df['churn'] == 1) & (df['international plan'] == 'no')]['total intl minutes'].max()    
# print(max_call)



        # iloc and loc 

# print(df.loc[0:5, "state":"area code"])                         # First argu specify number of records and second specify where to where
# print(df.iloc[0:5, 0:2])

        
        # for printing the last name of data set 
 
# print(df[-1:])                  # for last record
# print(df[:1])                   # for first record


        # apply function

# print(df.apply(np.max))                         # returns the max of all columns
"""
The apply method can also be used to apply a function to each row. To do this, specify axis=1. Lambda functions are very convenient in such scenarios. For example, if we need to select all states starting with W, we can do it like this:
"""
# print(df[df['state'].apply(lambda x : x[0] == 'W')].head())






        # Map method
"""
The map method can be used to replace values in a column by passing a dictionary of the form {old_value: new_value} as its argument:
"""


# d = {
#     "no" : False,
#     "yes" : True
# }

# df['international plan'] = df['international plan'].map(d)
# print(df)


""" The same thing can be done by replace method as well """

# d = {
#     "no" : False,
#     "yes" : True
# }

# df = df.replace({"international plan": d})
# print(df)





        # group by (for dividing data into specific groups)


# g = df.groupby("churn")                         # g is iterable object

# for data in g:
#     print(data)


# col_to_show = ["state", "account length", "area code", "international plan"]
# print(df.groupby("churn")[col_to_show].describe())

""" percentiles in the describe function allow us to change quartile values"""
# print(df.groupby("churn")[col_to_show].describe(percentiles=(0.2, 0.6, 0.9)))           




        # agg()                # for applying one or more than on aggregation functions 


# col_to_show = ["account length", "area code"]                  # only numeric data
# print(df.groupby('churn')[col_to_show].agg([np.max, np.min, np.mean, np.std]))


        # Summary tables (Contingency Tables)

# print(pd.crosstab(df['churn'], df['international plan']))
# print(pd.crosstab(df['churn'], df['international plan'], normalize=True))


        # Pivot table 
"""
It's basically used to apply some functions (aggregation function) to selected column and return output as table 
pivot_table method takes the following parameters:

values – a list of variables to calculate statistics for,
index – a list of variables to group data by,
aggfunc – what statistics we need to calculate for groups, ex. sum, mean, maximum, minimum or something else.
"""

# table = df.pivot_table(
#     ["total intl minutes", "total intl calls", "total intl charge"],
#     ["area code"],
#     aggfunc = "median"
# )

# print(table)


        # For adding multiple columns and create new one column for that

# Total_est = (
#         df['total day calls'] +
#         df['total eve calls'] +
#         df['total intl calls'] +
#         df['total night calls']
# )        


# df.insert(loc=len(df.columns), column="Total Calls", value=Total_est)
# print(df.columns)

# df['Total Calls'] = (
#         df['total day calls'] +
#         df['total eve calls'] +
#         df['total intl calls'] +
#         df['total night calls']
# )        


# print(df.head())





        # For deleting the column


# df.drop('Total Calls', axis=1, inplace=True)                  # For droping the column, axis = 1 specifies the column
# df = df.drop([1, 2])                                                 # For dropping the rows
# print(df.head())



        # Visualizations,      margin add new tab of total records

# print(pd.crosstab(df['churn'], df['international plan'], margins=True))    

# sns.countplot(x = 'international plan', hue = 'churn', data=df)
# plt.show()



# print(pd.crosstab(df['churn'], df['customer service calls'], margins=True))

# sns.countplot(x = 'customer service calls', hue='churn', data=df)
# plt.show()



# df['many_service_calls'] = (df['customer service calls'] >= 3).astype("int64")
# # print(pd.crosstab(df["many_service_calls"], df['churn'])

# sns.countplot(x = 'many_service_calls', hue = 'churn', data = df)
# plt.show()



# print(pd.crosstab(df['customer service calls'], df['churn']))
# sns.countplot(x = 'customer service calls', hue='churn', data=df)
# plt.show()











# print(df.columns)
# print(df.shape)

# print(df)
# print(df.head())
# print(df.tail())
# print(df.info())
# print(df.describe())
# print(df.describe(include=['bool', 'object']))

# df['churn'] = df['churn'].astype("int64")
# print(df)

# print(df['churn'].value_counts())
# print(df['churn'].value_counts(normalize=True))

# print(df.sort_values(by='total intl calls', ascending=True))
# print(df.sort_values(by=['total intl calls', 'customer service calls'], ascending=False))


# print(df['churn'].mean())
# print(df['churn'].mode())
# print(df['churn'].median())
# print(df[df['churn'] == 1].select_dtypes('number').mean())
# print(df[df['churn'] == 1]['account length'].mean())

# print(df[(df['churn'] == 1) & (df["international plan"] == 'no')]['total intl minutes'].max())

# print(df.loc[0:5, "state" : "area code"])
# print(df.iloc[0:4, 0:3])

# print(df[-1:])                # for printing last record

        # Apply function

# print(df.apply(np.max))        
# print(df[df['state'].apply(lambda x : x[0] == 'W')].head())
# print(df[df['state'].apply(lambda x : x[0] == 'W')].head())

        # Map and replace function

# d = {
#     "yes" : True,
#     "no" : False
# }        

# df['international plan'] = df["international plan"].map(d)
# print(df)

# df = df.replace({'international plan' : d})
# print(df)


        # groupby and agg() function

# g = df.groupby('churn')
# for data in g:
#     print(data)

# col_to_show = ["account length", "area code"]
# # print(df.groupby('churn')[col_to_show].describe())    
# print(df.groupby('churn')[col_to_show].describe(percentiles= [0.5, 0.7]))    
# print(df.groupby('churn')[col_to_show].agg([np.mean, np.min, np.max, np.std]))


        # Summary tables (Contingency Tables)

# print(pd.crosstab(df['international plan'], df['churn']))   
# print(pd.crosstab(df['international plan'], df['churn'], normalize=True))


        # Pivot Tables

# table = df.pivot_table(
#     ['total intl calls', 'total intl charge', 'total intl minutes'],
#     ['area code'],
#     aggfunc="mean"
# )

# print(table)



        # column add and delete


# df['Total Calls'] = (
#         df['total day calls'] + 
#         df['total eve calls'] +
#         df['total night calls'] + 
#         df['total intl calls']
# )


# print(df.head())


# df.drop('Total Calls', axis=1, inplace=True)                  # for dropping the column
# df = df.drop([1,2])                                                  # for dropping the row
# print(df.head())




        # Visualization

print(pd.crosstab(df['churn'], df['international plan'])) 

# sns.countplot(x = 'international plan', hue = 'churn', data=df)
# plt.show()

# sns.countplot(x = 'customer service calls', hue = 'churn', data=df)
# plt.show()

# sns.countplot(x = 'total day calls', hue = 'churn', data=df)
# plt.show()

df['Multiple calls'] = df['customer service calls'] > 3
sns.countplot(x = 'Multiple calls', hue = 'churn', data = df)
plt.show()