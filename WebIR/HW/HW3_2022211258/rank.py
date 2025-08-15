import pandas as pd
import os.path
from bs4 import BeautifulSoup
import math
from collections import defaultdict
import numpy

N = 100000000000
avdl = 500 
s = 0.2
k1 = 1.2
b = 0.75

rank_files = ['query1/rank.csv','query2/rank.csv','query3/rank.csv','query4/rank.csv','query5/rank.csv']

# Read df.csv
df_file = pd.read_csv('df.csv')
# print(df)


# tokenize a document to bag-of-words
def tokenize(document):
    characters = " .,!#$%^&*();:\n\t\\\"?!{}[]<>"
    terms = document.lower().split()
    return [term.strip(characters) for term in terms]


# compute VSM, Opaki-BM25 score
def score(query,document):
    score_vsm=0
    score_bm25=0
    query_tok=tokenize(query)
    document_tok=tokenize(document)
    dl=len(document_tok)
    terms = tokenize(query+' '+document)
    uniq_terms = set(terms)
    tf_dic = defaultdict(int)
    qtf_dic = defaultdict(int)
    '''STEP2: scan the query and document to get tf, qtf, dl, etc'''
    for term in uniq_terms:
        tf_dic[term] = document_tok.count(term)
        qtf_dic[term] = query_tok.count(term)
    '''STEP3: compute VSM score and BM25 score'''
    for term in query_tok:
        print(term)
        tf=tf_dic[term]
        qtf=qtf_dic[term]
        row=df_file.loc[(df_file['word'] == term)]
        count=row['count'].values.astype(int)
        if len(count):
            df=count[0]
        else:
            df=0
        print('tf=%f;qtf=%f;df=%d'%(tf,qtf,df))
        idf = math.log((N-df+0.5)/(df+0.5)+1)
        score_vsm += ((1+math.log(1+math.log(tf+1)))/((1-s)+s*dl/avdl))*qtf*idf
        score_bm25 += idf*(tf*(k1+1))/(tf+k1*(1-b+b*dl/avdl))
        print('score_vsm=%f;score_bm25=%f'%(score_vsm,score_bm25))
    return score_vsm,score_bm25


# Read all rank.csv
for i in range(5):
    file = pd.read_csv(rank_files[i],encoding_errors='ignore')
    query = file['query'].unique()[0]
    document = ''
    print(query)
    for j in range(20):
        '''STEP1: get the main body of the document'''
        page_path = 'query%d/%d.html'%(i+1,j+1)
        # file.loc[(file['id'] == -1),'vsm_score']=0
        # file.loc[(file['id'] == -1),'bm25_score']=0
        if os.path.isfile(page_path):
            with open(page_path) as page:
                soup = BeautifulSoup(page, 'html.parser')
                # kill all script and style elements
                for script in soup(["script", "style"]):
                    script.extract()    # rip it out
                text = soup.get_text()
                lines = (line.strip() for line in text.splitlines())
                # break multi-headlines into a line each
                chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
                # drop blank lines
                text = '\n'.join(chunk for chunk in chunks if chunk)
                document = text
            score_vsm,score_bm25=score(query,document)
            # rewrite to original files
            file.loc[(file['id'] == (j+1)),'vsm_score']=score_vsm
            file.loc[(file['id'] == (j+1)),'bm25_score']=score_bm25
        file.to_csv(rank_files[i],index=False)

for i in range(5):
    file = pd.read_csv(rank_files[i],encoding_errors='ignore')
    vsm_score_list=[]
    bm25_score_list=[]
    for row in file.values:
        vsm_score_list.append(row[8])
        bm25_score_list.append(row[10])
    vsm_rank=numpy.argsort(vsm_score_list)
    bm25_rank=numpy.argsort(bm25_score_list)
    # print(vsm_rank)
    for j in range(20):
        file.loc[vsm_rank[j],'vsm_rank'] = 20-j
        file.loc[bm25_rank[j],'bm25_rank'] = 20-j
    file.to_csv(rank_files[i],index=False)
        
# file = pd.read_csv(rank_files[0],encoding_errors='ignore')
# for row in file.values:
#     print(row[6])


