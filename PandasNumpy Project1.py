import pandas as pd

df = pd.read_csv("netflix.csv")

#print(df.head())
#print(df.shape)
print(df.info())

import pandas as pd

df = pd.read_csv("netflix.csv")

#tv_ratings = df[df['rating'].str.startswith("TV")]
non_tv_ratings = df[~df['rating'].str.startswith("TV")]

print(non_tv_ratings.info())


import pandas as pd

df = pd.read_csv("netflix.csv")
#for filtering the column with TV-14
filtered = df[df["rating"] == "TV-14"]

count = len(df[df["rating"] == "TV-14"]) 
#for counting the number of filtered ones
print(count)


#Another example of the same
import pandas as pd

df = pd.read_csv("netflix.csv")

filtered = df[df["ratinglevel"] == "Parents strongly cautioned. May be unsuitable for children ages 14 and under."]
count = len(df[df["ratinglevel"] == "Parents strongly cautioned. May be unsuitable for children ages 14 and under."])
print(count)

import pandas as pd

df = pd.read_csv("netflix.csv")

filtered = df[df["release_year"] == 2006]

count = len(df[df["release_year"] == 2006])

print(count)

###################################################
#Numpy with Pandas

import pandas as pd
import numpy as np

df = pd.read_csv("netflix.csv")

scores = df["user_rating_score"].to_numpy()
print(scores)

#######################################################

import pandas as pd
import numpy as np

df = pd.read_csv("netflix.csv")

# Step 1: Filter (pandas) — isolate the two groups you care about
tv14_scores = df[df["rating"] == "TV-14"]["user_rating_score"].to_numpy()
tvma_scores = df[df["rating"] == "TV-MA"]["user_rating_score"].to_numpy()

# Step 2: Analyze (numpy) — turn raw numbers into an answer
print("TV-14 average rating:", np.mean(tv14_scores))
print("TV-MA average rating:", np.mean(tvma_scores))
print("TV-14 count:", len(tv14_scores))
print("TV-MA count:", len(tvma_scores))

#########################################################
import pandas as pd

df = pd.read_csv("netflix.csv")

locationdf = df.iloc[10,2]
print(locationdf)