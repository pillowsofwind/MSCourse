# Code to read provided csvs. Not necessary to use in your code.

rank_files = ['query1/rank.csv','query2/rank.csv','query3/rank.csv','query4/rank.csv','query5/rank.csv']
output_path = ['query1/evaluation.csv','query2/evaluation.csv','query3/evaluation.csv','query4/evaluation.csv','query5/evaluation.csv']
import pandas as pd
import numpy as np
import math

columns = ['SE','query','description','rank','id','annotation1','annotation2','vsm_rank','vsm_score','bm25_rank','bm25_score']

# def cal_map(docs):

def cal_map(docs,ranks,se_name,output=None,nans=0):
    num=len(docs)
    assert(num%10==0)
    num-=nans
    sorted_ranks=np.argsort(ranks)
    N=np.sum(docs) # all relevant results
    # print(se_name)
    # print(num)
    # print(docs)
    # print(N)
    # print(sorted_ranks)
    recall=np.zeros(num)
    precis=np.zeros(num)
    retrv_rel=0
    retrv_num=0
    for idx in range(num):
        cur_doc=docs[sorted_ranks[idx]]
        retrv_num+=1
        retrv_rel+=cur_doc
        # record recall and precision
        recall[idx]=retrv_rel/N
        precis[idx]=retrv_rel/retrv_num
    # print(recall)
    # print(precis)
    total_precis=0
    # interpolate precision
    cur_min=precis[num-1]
    for i in range(num):
        if precis[num-1-i]<cur_min:
            precis[num-1-i]=cur_min
        else:
            cur_min=precis[num-1-i]
    idx = num-1
    total_precis=0
    for i in range(11):
        step = (10-i)/10
        while recall[idx]>step and idx>=0:
            idx-=1
        total_precis+=precis[idx]
    map11=total_precis/11
    print('MAP-%s=%f'%(se_name,map11))
    output.loc[len(output.index)] = ['MAP-%s'%(se_name), map11] 


def cal_ndcg(n,docs,ranks,se_name,output=None):
    perfect_ranking=np.sort(docs)
    perfect_ranking=perfect_ranking[::-1]
    dcg=0
    dcg_perfect=0
    sorted_ranks=np.argsort(ranks)
    retrieved=[]
    for i in range(len(ranks)):
        retrieved.append(docs[sorted_ranks][i])
    # print(retrieved)
    # print(perfect_ranking)
    for i in range(n):
        cur_doc=docs[sorted_ranks[i]]
        if i==0:
            dcg+=cur_doc
            dcg_perfect+=perfect_ranking[i]
        else:
            dcg+=(cur_doc/math.log(i+1,2))
            dcg_perfect+=(perfect_ranking[i]/math.log(i+1,2))
        # print('dcg=%f;dcg_perfect=%f'%(dcg,dcg_perfect))
    ndcg=dcg/dcg_perfect
    print('NDCG@%d-%s=%f'%(n,se_name,ndcg))
    output.loc[len(output.index)] = ['NDCG@%d-%s'%(n,se_name), ndcg] 


def cal(file,output):
    docs=np.zeros(20)
    docs_ndcg=np.zeros(20)
    annotation1=file['annotation1']
    annotation2=file['annotation2']
    # calculate Kappa
    total_judge_num=len(annotation1)
    actual_agreement_num=0
    actual_agreement_num_2=0
    anno1=np.zeros(6) # -2 ==> 0, start from 0 is ok
    anno2=np.zeros(6)
    anno1_2=np.zeros(2)
    anno2_2=np.zeros(2)
    for i in range(total_judge_num):
        avg_rel=(annotation1[i]+annotation2[i])/2
        if avg_rel>0:
            docs[i]=1 # an relevant doc
        if avg_rel>=2:
            docs_ndcg[i]=3
        elif avg_rel>0:
            docs_ndcg[i]=2
        elif avg_rel>-1:
            docs_ndcg[i]=1
        else:
            docs_ndcg[i]=0
        anno1[annotation1[i]+2]+=1
        anno2[annotation2[i]+2]+=1
        if annotation1[i]==annotation2[i]:
            actual_agreement_num+=1
        a1=int(annotation1[i]>0)
        a2=int(annotation2[i]>0)
        anno1_2[a1]+=1
        anno2_2[a2]+=1
        if a1==a2:
            actual_agreement_num_2+=1
    pa=actual_agreement_num/total_judge_num
    pe=np.dot(anno1,anno2)/pow(total_judge_num,2)
    kappa5=(pa-pe)/(1-pe)
    pa2=actual_agreement_num_2/total_judge_num
    pe2=np.dot(anno1_2,anno2_2)/pow(total_judge_num,2)
    kappa2=(pa2-pe2)/(1-pe2)
    print('kappa2=%f\nkappa5=%f'%(kappa2,kappa5))
    # write dataframe
    df = pd.DataFrame({'measure':['kappa2','kappa5'],'score':[kappa2,kappa5]})
    # calculate MAP
    se1_name=file['SE'][0]
    se2_name=file['SE'][10]
    # find nans
    nans=0
    for i in range(20):
        if np.isnan(file['vsm_rank'][i]):
            nans+=1
    cal_map(docs[0:10],[r-1 for r in file['rank'][0:10]],se1_name,df)
    cal_map(docs[10:20],[r-1 for r in file['rank'][10:20]],se2_name,df)
    cal_map(docs,[r-1 for r in file['vsm_rank']],'VSM',df,nans)
    cal_map(docs,[r-1 for r in file['bm25_rank']],'BM25',df,nans)
    # calculate NDCG@n
    cal_ndcg(5,docs_ndcg[0:10],[r-1 for r in file['rank'][0:10]],se1_name,df)
    cal_ndcg(5,docs_ndcg[10:20],[r-1 for r in file['rank'][10:20]],se2_name,df)
    cal_ndcg(5,docs_ndcg,[r-1 for r in file['vsm_rank']],'VSM',df)
    cal_ndcg(5,docs_ndcg,[r-1 for r in file['bm25_rank']],'BM25',df)
    cal_ndcg(10,docs_ndcg[0:10],[r-1 for r in file['rank'][0:10]],se1_name,df)
    cal_ndcg(10,docs_ndcg[10:20],[r-1 for r in file['rank'][10:20]],se2_name,df)
    cal_ndcg(10,docs_ndcg,[r-1 for r in file['vsm_rank']],'VSM',df)
    cal_ndcg(10,docs_ndcg,[r-1 for r in file['bm25_rank']],'BM25',df)
    # print(df)
    df.to_csv(output,index=False,sep=',')
        

# Read all rank.csv
for i in range(5):
    file = pd.read_csv(rank_files[i],encoding_errors='ignore')
    file_columns = file.columns.to_list()
    assert(columns == file_columns) # check whether column names are correct.
    # print(file)
    cal(file,output_path[i])