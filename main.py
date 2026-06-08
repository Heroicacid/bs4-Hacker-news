from bs4 import BeautifulSoup
import requests
# import lxml
#if we want to work with xml files, we should first import lxml, then instead of html.parser, we type lxml

#we can download the data from website using requests module
#saving the data in a var
response = requests.get("https://news.ycombinator.com/news")

#this is basically equivalent to opening a html file and read through it
#the yc_webpage is the html structure
yc_webpage = response.text
soup = BeautifulSoup(yc_webpage, "html.parser")
# print(soup.title)

#select the first element that has .titleline class
#just use find or find_all for God's sake
articles = soup.find_all(name= "span", class_= "titleline")
# print(articles)

texts = []
links = []
for tag in articles:
    articles_text = tag.getText()
    articles_link = tag.a.get("href")
    texts.append(articles_text)
    links.append(articles_link)

#using list comprehension
article_upvote = [int(score.getText().split(" ")[0]) for score in soup.find_all(name= "span", class_= "score")]

# print(texts)
# print(links)
# print(article_upvote)

highest_vote = max(article_upvote)
index = article_upvote.index(highest_vote)
# print(links[index])
# print(texts[index])
print(yc_webpage)



















# #you can't directly print the content of the html in the terminal, after getting hold of the contents, we use bs4
# with open ("website.html", encoding= "utf8") as file:
#     contents = file.read()
#
# #we pass contents as the markup parameter. HTM(markup)L. markup refers to all the text in the .html file
# #because bs4 works for both XML and HTML files, we should specify whether the file is in xml or html format
# soup = BeautifulSoup(contents, "html.parser")
#
# # #so we have the html structure as an object
# # print(soup.title)
# #
# # #print name of the tag
# # print(soup.title.name)
# #
# # #text of the title
# # print(soup.title.string)
#
# # #print the whole html code
# # print(soup.prettify())
#
# #print the first anchor tag in the website (or the paragraph tag)
# # print(soup.p)
#
# # #get all the specific tags
# all_anchor_tags = soup.find_all(name= "a")
# # print(all_anchor_tags)
#
# # for tag in all_anchor_tags:
# #     #just printing the texts of the tags
# #     # print(tag.get_text())
# #
# #     #getting the value of an attribute
# #     print(tag.get("href"))
#
# #in here, we only want the first h1 tag to be printed, but we can also specify its id in case
# # there are more than one h1 tags
# #if we want to find all the h1 tags, we should use find_all
# heading = soup.find(name= "h1", id= "name")
# # print(heading)
#
# # #we can do the same with class attrib
# # section_heading = soup.find(name= "h3", class_= "heading")
# # print(section_heading.name)
# # print(section_heading.get("class"))
#
# #if we want to access a specific e.g. an anchor tag, we should find how it is unique.
# #for example if it sits inside a p tag
# #we use CSS selectors
# #select_one only gets the first a tag which sits in a p tag
# #using select, we receive all  a tags that sit inside a p tag
# company_url = soup.select_one(selector="p a")
#
# #get the selector which refers to the id=name
# name = soup.select_one(selector="#name")
# print(company_url)
# print(name.string)
#
# #for elements that have heading class
# headings = soup.select(selector=".heading")
# print(headings)