from .common import integer,number,identifier,unique_ids

def run(data):
 runs=data['rankings'];unique_ids(runs);constants=data.get('constants',[0,60]);depths=data.get('depths',[10]);experiments=[]
 if not 1<=len(runs)<=30 or len(constants)*len(depths)>100:raise ValueError('bounds')
 if not isinstance(constants,list) or not constants or not isinstance(depths,list) or not depths:
  raise ValueError('grid')
 for depth in depths:
  integer(depth,1,1000)
 maximum_contributions = 200000
 contribution_count = len(constants)*sum(min(depth,len(run['items'])) for depth in depths for run in runs)
 if contribution_count > maximum_contributions:
  raise ValueError('contribution budget')
 for run in runs:
  items=run['items']
  if not isinstance(items,list)or len(items)>1000 or len(items)!=len(set(items)):raise ValueError('ranking')
  for item in items:identifier(item)
  number(run.get('weight',1),0,1e6)
 for constant in constants:
  number(constant,0,1e6)
  for depth in depths:
   integer(depth,1,1000);scores={};parts={}
   for ranking in runs:
    for rank,doc in enumerate(ranking['items'][:depth],1):
     contribution=ranking.get('weight',1)/(constant+rank);scores[doc]=scores.get(doc,0)+contribution;parts.setdefault(doc,[]).append({'ranking':ranking['id'],'rank_1based':rank,'contribution':contribution})
   ordered=sorted(scores,key=lambda d:(-scores[d],d));experiments.append({'constant':constant,'depth':depth,'ranking':[{'id':d,'score':scores[d],'contributions':parts[d]}for d in ordered]})
 return {'experiments':experiments,'distinct_rank_orders':len({tuple(r['id']for r in e['ranking'])for e in experiments}),'model':'classical_weighted_reciprocal_rank_fusion_parameter_counterexamples_not_relevance_evaluation'}
