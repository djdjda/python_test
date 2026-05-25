import json
import requests
#def test_api(index,key):
headers = {
      "authority": "f-api.wps.cn",
      "accept": "application/json, text/plain, */*",
      "accept-language": "zh-CN,zh;q=0.9,en;q=0.8",
      "cache-control": "no-cache",
      "content-type": "application/json; charset=utf-8",
      "origin": "https://f.wps.cn",
      "pragma": "no-cache",
      "referer": "https://f.wps.cn/",
      "sec-ch-ua": "\"Google Chrome\";v=\"119\", \"Chromium\";v=\"119\", \"Not?A_Brand\";v=\"24\"",
      "sec-ch-ua-mobile": "?0",
      "sec-ch-ua-platform": "\"Windows\"",
      "sec-fetch-dest": "empty",
      "sec-fetch-mode": "cors",
      "sec-fetch-site": "same-site",
      "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
      "x-encrypt-alg": "aes-128-ofb",
      
  }
index="/"+"sign-up-list"
data={}  
url="https://api.hd.chaoxing.com/mh/v3/activity"+index
payload = {
    "preParams": "ignoreSignUpPosition=true&openBrowserQs=false",
    "classies": [],
    "isMobile": True,
    "page": 1,
    "pageId": 1243720,
    "pageSize": None,
    "uid": "404117500",
    "vc3": "dgVmfl52K45EFk/QL6Qiu1XmjTiSqwBt4sQcNoa8fryYXMHBk4ImFgnll99+UHEXfIsALwseroTtpsXYrGu0nwShbuv/taRP5jHxHT2CQ+xWYP",
    "websiteId": 631582,
    "wfwfid": 44165,
    "_d": "1778924580290",
}

response=requests.post(url,json=payload,headers=headers)
# 提取并整齐显示
data=response.json()
print("=" * 50)
print(f"{'课程名称':<15} {'已报名':<10} {'状态':<10}")
print("-" * 50)

for item in data['data']["results"]:
    fields = {f["flag"]: f["value"] for f in item["fields"]}
    
    name   = fields.get("1")     # 报名名称
    count  = fields.get("5")     # 已报名人数
    status = fields.get("130")   # 按钮状态
    
    print(f"{name:<15} {count:<10} {status:<10}")

print("=" * 50)

"""data = json.loads(response.text)

#item["fields"]                   # 字段数组，用 flag 区分

for item in data["data"]["results"]:
    fields = {f["flag"]: f["value"] for f in item["fields"]}
    name   = fields.get("1")     # flag=1 是报名名称
    count  = fields.get("5")     # flag=5 是报名人数
    status = fields.get("130")
print(response.text)
print(data)"""



#没有登陆时，payload中uid为空，登陆后uid为用户id
""" payload = {
    "preParams": "ignoreSignUpPosition=true&openBrowserQs=false",
    "pageSize": None,
    "pageId": 1243720,
    "uid": "",
    "classifies": [],
    "isMobile": True,
    "page": 1,
    "vc3": "",
    "websiteId": 631582,
    "wfwfid": 44165,
    "_d": "",
}"""
