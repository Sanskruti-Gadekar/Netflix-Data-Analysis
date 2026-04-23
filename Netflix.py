import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

file_path = r"C:\Users\HP\Downloads\moviedatabase_clean.csv"
df = pd.read_csv(
    file_path,
    engine='python',        # more tolerant parser
    on_bad_lines='skip',    # skips malformed rows
    encoding='latin1'       # avoid Unicode errors
    
)
print("Shape of dataframe after skipping bad rows:", df.shape)

df = df.dropna(subset=['Title', 'Genre', 'Release_Date'])
print(df.count())
print("Total rows:", len(df))
print(df.head())
print(df.info())
print(df['Genre'].head())
print(df.duplicated().sum())

print(df.describe())

# '''
# we have 9826 rows and 9 coloumns .
# our dataset looks tidy with no null values nor duplicates
# drop overview , original language,poster url
# genre column has comma separated value and white spaces that needs to be handled and casted into category
# and convert release date '''
# # print(df.head(10))
df['Release_Date']=pd.to_datetime(df['Release_Date'])
print(df['Release_Date'].dtypes)
df['Release_Date']=df['Release_Date'].dt.year
print(df['Release_Date'].dtypes)
# print(df.head())
#dropping the coloumns
cols=['Overview','Original_Language','Poster_Url']
df.drop(cols,axis = 1, inplace=True)
print(df.columns)
print(df.head())
# arrange according to vote average : popular average below average ,not popular
df["Vote_Average"]=pd.to_numeric(df['Vote_Average'])
print(df["Vote_Average"].describe()) 
def categorize_col(df,col,labels):
    ####desc=df[col].describe()
    edges=[df[col].describe()['min'],
           df[col].describe()['25%'],
           df[col].describe()['50%'],
           df[col].describe()['75%'],
           df[col].describe()['max']
           ]
    df[col]=pd.cut(df[col],bins=edges,labels=labels,duplicates='drop')
    return df 
labels=["not_popular","below_avg","average","popular"]
categorize_col(df,'Vote_Average',labels)
print(df[['Vote_Average']].head())
print(df['Vote_Average'].unique())
# print(df.head())
print(df['Vote_Average'].value_counts())
df.dropna(inplace=True)
print(df.isna().sum())
#we would split genres into a list and then explode our dataframe to hve only one genre per row for each movie 
df["Genre"]=df['Genre'].str.split(', ')
df=df.explode("Genre").reset_index(drop=True)
print(df.head())
##casting  column into category 
df['Genre']=df['Genre'].astype('category')
print(df['Genre'].dtypes)
print(df.info())  ##--------> data changes to 25551 frm 9826
print(df.nunique())
##data visualisation 
sns.set_style("whitegrid")
##what is the most frequent genre of movies released on netflix
df['Genre'].describe()    #count=25551 unique=19 top=darma freq=3715
sns.catplot(y='Genre', data=df,kind="count", order=df['Genre'].value_counts().index,color='#FFFF00')
plt.title("Genre coloumn distribution ")
plt.show()
###which has highest vote in vote_average coloumn
sns.catplot(y="Vote_Average",data=df,kind="count", order=df['Vote_Average'].value_counts().index,color='#808080')
plt.title("Votes Distribution")
plt.show()

###what movie has got the highest popularity ?what is its genre

df[df['Popularity']==df['Popularity'].max()]

##3what movie has got the highest popularity ?what is its genre
df[df['Popularity']==df['Popularity'].max()]

###which year has most movie filmed?
df['Release_Date'].hist()
plt.title('Release date distribution')
plt.show()
 

   




