# Report

## Implementation

The source code is given in `./eval.py`.

If the `docID=-1`, which means the certain html page is not found, the certain query is skipped in the VSM/BM25 ranking. This won't affect the NDCG@n computation, since the numbmer of ranked queries is well above 10. However, when implementing the 11-point MAP, we need to cross out the queries where the `docID=-1`.

## Annotation consistency

This is measured by the Cohen's Kappa measure. I have the following observations:
- the Kappa2 score is often higher than the Kappa5 score. This is easy to understand because the classification criteria of Kappa5 are more detailed and therefore difficult to obtain strict agreements among judges.
- Using the agrrement levels - rule of thumb 2 for all the Kappa2 scores, I find 2 of the annotations are in the *fair* category, with 2 in the *moderate* category, and 1 in the *perfect* category. 
- For the annotations that fall into the perfect category, the query is 'is it healthy to sleep at noon'. I suppose this query results in an easy judgement because it not really involves human perception and behavior.

## SE performance

This is measured by the 11-point MAP and the NDCG@n metrics. The higher the scores, the better the performance.
There are 4 SEs in my 5 queries. Baidu, Bing, Google, and Ecosia. In almost every 1-versus-1 competition, Bing gets higher MAP, NDCG@5, and NDCG@10 scores than Baidu and Ecosia, by a huge margin in some cases. Google achieves slightly higher NDCG scores than Bing. For both Bing and Google, the two all-rounder SEs in my case, can get bad MAP scores.
In general, I think Google and Bing can be treated as the *tier 1* SEs by the metrics, and they achieve better performance in comparison with Baidu and Ecosia.

## Your Ranking model performance

The BM25 model is better than the VSM model in almost every query. This is easy to understand. I also noticed that the BM25 is not as good as Bing or Google, but may be on par with Baidu and Ecosia in some metrics. This may be because commercial SEs not only have content-based ranking but also link-based ranking, as well as other reranking techniques.

## Evaluation difficulties

I find the two metrics of a certain SE/ranking algorithm can conflict in some cases, i.e., an SE gives a bad MAP score but splendid NDCG scores.

## Other observations

For some queries with poor annotation consistency, it seems more likely to occur the *metric-inconsistency* as mentioned above.