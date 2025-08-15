from urllib.request import urlopen
from bs4 import BeautifulSoup
from urllib.parse import quote
import types
import re
import requests
from pyquery import PyQuery as pq
import json

def searchBing(prefix, query, query_num):
    url = quote(prefix+query, safe='/:?=')
    url = url + "&setmkt=en-us"
    headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36'
        }
    print(url)
    # html = html_page.read() 
    # html_page = urlopen(url)
    html_page = requests.get(url,headers=headers)
    # print(html_page.text)
    # file = open('res.html',"w")
    # file.write(html_page.text)
    # file.close()
    
    # print(html)
    bs_obj = BeautifulSoup(html_page.text,"html.parser")
    # print(bs_obj)
    items = bs_obj.findAll("li", {"class":"b_algo"})
    # print(items)
    rank = 0
    res = []
    for item in items:
        if rank >= 10:
            break
        rank = rank + 1
        head = item.find("a", h=re.compile('^(ID=SERP\,[0-9]+\.[0-9]+$)'))
        title = head.get_text()
        # if title.find("http") != -1:
        #     title = title[0:title.index("http")]
        item_url = head.attrs["href"]
        # print(rank)
        # print(title)
        # print(item_url)
        res.append({"rank":rank,"title":title,"url":item_url})

    # write results
    res_filepath="../SE_BING_"+str(query_num)+"_2022211258.json"
    with open(res_filepath,'w') as file:
        for item in res:
            file.write(json.dumps(item,ensure_ascii=False)+'\n')


def searchGoogle(prefix, query, query_num):
    url = quote(prefix+query, safe='/:?=')
    headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36'
        }
    print(url)
    # html = html_page.read() 
    # html_page = urlopen(url)
    html_page = requests.get(url,headers=headers,allow_redirects=False,
                verify=False,
                timeout=30,)
    
    pq_content = pq(html_page.text)
    # file = open('res.html',"w")
    # file.write(html_page.text)
    # file.close()


    rank = 0
    res = []
    for p in pq_content.items("a"):
        if rank >= 10:
            break
        if p.attr("href") is not None:
                pa = p.parent()
                if pa.is_("div"):
                    ppa = pa.parent()
                    if ppa.attr("class") is not None:
                        rank = rank + 1
                        title = p("h3").text()
                        item_url = p("href").eq(0).text()
                        res.append({"rank":rank,"title":title,"url":item_url})
        
    # rank = 0
    # res = []
    # for item in items:
    #     if rank > 10:
    #         break
    #     rank = rank + 1
    #     head = item.find("a", h=re.compile('^(ID=SERP\,[0-9]+\.[0-9]+$)'))
    #     title = head.get_text()
    #     # if title.find("http") != -1:
    #     #     title = title[0:title.index("http")]
    #     item_url = head.attrs["href"]
    #     # print(rank)
    #     # print(title)
    #     # print(item_url)
    #     res.append({"rank":rank,"title":title,"url":item_url})

    # write results
    res_filepath="../SE_GOOGLE_"+str(query_num)+"_2022211258.json"
    with open(res_filepath,'w') as file:
        for item in res:
            file.write(json.dumps(item,ensure_ascii=False)+'\n')

# searchBing("https://www.bing.com/search?q=","jean+sibelius+wife",1)
# searchBing("https://www.bing.com/search?q=","latex+pgfplots+bar",2)
# searchGoogle("https://www.google.com/search?q=","jean+sibelius+wife",1)
# searchGoogle("https://www.google.com/search?q=","latex+pgfplots+bar",2)
