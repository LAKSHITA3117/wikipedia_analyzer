import json,re
from urllib.parse import quote
from urllib.request import Request,urlopen
title=input("Wikipedia page title: ").strip()
url="https://en.wikipedia.org/api/rest_v1/page/summary/"+quote(title.replace(" ","_"))
try:
    req=Request(url,headers={"User-Agent":"PythonStudentProject/1.0"})
    with urlopen(req,timeout=20) as r: data=json.loads(r.read())
    text=data.get("extract",""); print("\n",data.get("title",title),"\n",text)
    words=re.findall(r"[a-zA-Z]{3,}",text.lower())
    from collections import Counter
    print("\nFrequent words:",Counter(words).most_common(10))
except Exception as e: print("Could not retrieve page:",e)
