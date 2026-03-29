#LLM calls are slow + expensive 
# so we Cache previous responses

#pip install redis  
#for caching

import redis
import json

r = redis.Redis(host='localhost', port=6379, db=0)

def get_cache(query):
    
    data = r.get(query)
    if data:
        return json.loads(data)
    return None
def get_cache(user_id, query):
    return r.get(f"{user_id}:{query}")
#All users share same memory... so, we added user sessions.
#Each user has:
#separate history
#separate cache

def set_cache(query, response):
    r.set(query, json.dumps(response))