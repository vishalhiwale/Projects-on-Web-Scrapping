# -*- coding: utf-8 -*-
"""
Created on Sun Jul 13 16:48:38 2025

@author: vishal
"""

# -*- coding: utf-8 -*-
"""
Created on Sun Jul 13 00:24:18 2025

@author: vishal
"""
# Importing Required Libraries
from bs4 import BeautifulSoup as bs
from requests import get

page_num_list=list(range(1,17)) # Pages of review from 1 to 10
page_num_list

# Creating a list which stores the 10 pages of reviews in html format
total_pages=[] 

# getting the page by page number
for page_num in page_num_list :
    # for all page number in page number list one-by-one
    url = f"https://www.careers360.com/university/indian-institute-of-technology-bombay/reviews?page={page_num}"
    # url with different page number {page_num} at every instance
    page = get(url)
    # getting page
    print(page)
    # printing response
    total_pages.append(bs(page.content, 'html.parser'))
    # appending the html.parser of page content to total_pages
    print("#--------------------------#")
    # show the ending of instances


### For Page One (0th Page)

card = total_pages[0].find_all('div', class_='review_card')
# Give all cards in the 0th page

card[0]
# 0th card of review

review_title = card[0].find_all('h3')[0].get_text()
review_title
# Reviews title of 0th card of 0th page

review_feature_list = [x.get_text() for x in card[0].find_all('strong')]
review_feature_list
# List of Review Feature of 0th card of 0th page
len(review_feature_list) # 5

review_content = [y.get_text() for y in card[0].find_all('p')]
review_content
# Review Content of Each Review Feature Side by Side (Adjecently - same index)
# of 0th card of 0th page
len(review_content) # 5

# Length of review_feature_list and review_content must be same

### For page 5

card = card = total_pages[4].find_all('div', class_='review_card')

# Review Title of 0th card : Good experiance in 'h3' Tag
review_title = card[0].find_all('h3')
review_title
# Review Title of 0th card : Autonomous college in 'h3' Tag

# Review feature of card 0

review_feature_list = card[0].find_all('strong')
review_feature_list


# =============================================================================
# Extracting Reviews Titles List
# =============================================================================
review_title_list=[]
# creating of reviews title list
for page_num in range(0, len(total_pages)):
    # Access all pages from 0th to 9th (Total 10 pages)
    card = total_pages[page_num].find_all('div', class_='review_card')
    # Getting all cards of pages[page_num] (if page_num=0, cards of 0th pages)
    for card_num in range(0, len(card)):
        # Access all the card of page[page_num] from 0th to length of cards
        review_title_list.append(card[card_num].find_all('h3')[0].get_text())
        # Getting Text of Review Title of Each Card and append it into 
        # review_title_list
    
"""
We got total 100 Review Titles from 10 card each from 10 pages
"""

# =============================================================================
# Extracting Feature Dictionary
# =============================================================================

# First Extracting Feature
feature_list=[]
# Creating a feature_list to store the feature names
for page_num in range(0, len(total_pages)):
    # Access all the pages from 0th to 9th (Total 10 Pages)
    card = total_pages[page_num].find_all('div', class_='review_card')
    # Getting all cards of page[page_num]
    for card_num in range(0, len(card)):
        # Access all card of page[page_num] from 0th to length of card
        feature_list += [x.get_text() for x in card[card_num].find_all('strong')]
        # getting list of text of feature name (feature) of perticular card
        # and add it to the feature_list

# creating set of feature list to delete more than one occurance
feature_list = set(feature_list)
print(feature_list)
# {'Value for Money', 'Academics', 'College Infrastructure',
# 'Others', 'Placements', 'Campus Life'}

# Creating a Review Dictionary With All Feature
review_dict = {
    'Value for Money' : [],
    'Academics' : [],
    'College Infrastructure' : [],
    'Others' : [],
    'Placements' : [],
    'Campus Life' : []
}

# Extracting feature value and assigning into Review Dictionary
import numpy as np

for page_num in range(0, len(total_pages)):
    # Access all the Pages
    card = total_pages[page_num].find_all('div', class_='review_card')
    # Getting all the card from page[page_num]
    for card_num in range(0, len(card)):
        # Access all the card from 0th to length of cards
        feature = [f.get_text() for f in card[card_num].find_all('strong')]
        # Getting feature name list of perticular card in feaure
        review_content = [c.get_text() for c in card[card_num].find_all('p')]
        # Getting feature content (feature review content) of all feature
        # of perticular card which are adjacent in two different list
        for main_feature in feature_list:
            # checing for feature in main feature list (feature_list)
            if main_feature in feature:
                # if main_feature is in feature (feature name list of pertiuclar card)
                index = feature.index(main_feature)
                # finding the index of feature in feature (list of feature of perticular card)
                review_dict[main_feature].append(review_content[index])
                # appending same index review conent to feature in review_dict
                # dictionary of reviews
            else:
                # if main_feature is not in feature (list of feature of perticular card)
                review_dict[main_feature].append(np.nan)
                # append Nan value to the feature in review_dict
                
# =============================================================================
# Creating DataFrame
# =============================================================================
# import important libraries
import pandas as pd

df = pd.DataFrame()
# create a DataFrame df

df['review_title'] = review_title_list
# add review title in the 'review_title' column of DataFrame

reviews = pd.DataFrame(review_dict)
# Create another DataFrame from review_dict (dictionary of reviews along the review features)

df = pd.concat((df, reviews), axis=1)
# concatinate the two DataFrame df and reviews and assign into df

df.to_csv("IIT-BOM_review.csv", index=False)
# Save DataFrame df to CSV File

df = pd.read_csv("IIT-BOM_review.csv")
