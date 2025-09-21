# -*- coding: utf-8 -*-
"""
Created on Fri Jul 11 21:20:40 2025

@author: vishal
"""

"""
Getting College Review from the Web Scrapping

College Name : 
"""

# Import Important Libraries
from bs4 import BeautifulStoneSoup as bs
from requests import get

url="https://www.careers360.com/colleges/reviews?college_id=5322"
page = get(url)
page

# Apply HTML Parser
# soup = bs(page.content, 'html.parser', features='lxml')
soup = bs(page.content, features='lxml')
soup

print(soup.prettify())

title = soup.find_all('h2', class_='headingH2')
title

review_title=[]
for i in range(len(title)):
    review_title.append(title[i].get_text())

print(review_title)
len(review_title)

# =============================================================================

review_dict = {
    'Academics': [ ],
    'Anything Else': [ ],
    'Campus Life': [ ],
    'College Infrastructure': [ ],
    'Placements': [ ]
    }

card = soup.find_all('div', class_='collegeReviewlisting_card')
# len(card) # 13

feature_list = ['Academics','Campus Life','College Infrastructure', 'Placements', 'Anything Else']

import numpy as np

for a in range(0, len(card)): # all card from 0 to 12 (total 13 cards)
    review_content = card[a] # select a number card
    feature = [f.get_text() for f in review_content.find_all('h4')]
    # create list of fetures in the card
    
    # print(feature)
    review = [r.get_text() for r in review_content.find_all('p')[1:]]
    # create list of review in of card from 1st index,
    # cause in 0th index there are unneccesary infomation
    
    # print(review)
    for main_feature in feature_list:
        # selecting main_feature from feature list
        
        if main_feature in feature :
            # if main_feature is in the feature list of card
            
            index = feature.index(main_feature)
            # find the index of feature in feature list of card
            
            review_dict[main_feature].append(review[index])
            # appending the reveiw with same index of feature in feature list of card
            # into to dictionary of reviwe where key is same feature
            
        else:
            # if main_feature not in feature list of card
            
            review_dict[main_feature].append(np.nan)
            # append Nan value in that place of feature in review_dict
            
# =============================================================================
# Creating a DataFrame
import pandas as pd
df = pd.DataFrame()
df['review_title'] = review_title
review_df = pd.DataFrame(review_dict)

df = pd.concat((df, review_df), axis=1)
df.to_csv("MIT-CSN_review.csv")
