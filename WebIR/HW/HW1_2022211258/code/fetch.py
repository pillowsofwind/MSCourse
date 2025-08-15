import json
import requests

def fetch(path, SE, query):
    file_prefix="../Target_Pages/TP_"+SE+"_"+str(query)+"_"
    with open(path,'r') as file:
        for line in file.readlines():
            json_obj=json.loads(line)
            url=json_obj['url']
            rank=json_obj['rank']
            headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36'
                }
            print(url)
            html_page = requests.get(url,headers=headers)
            save_path = file_prefix+str(rank)+"_2022211258.html"
            with open(save_path,'w') as f:
                f.write(html_page.text)

            
        
# fetch('../SE_BING_1_2022211258.json',"BING",1)
# fetch('../SE_BING_2_2022211258.json',"BING",2)
# fetch('../SE_GOOGLE_1_2022211258.json',"GOOGLE",1)
fetch('../SE_GOOGLE_2_2022211258.json',"GOOGLE",2)