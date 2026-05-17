import json
import requests
headers = {
    "Authorization": "OAuth 2dstgvnnc9h8t5h9cilqva561p4nfh",
    "Client-Id": "kimne78kx3ncx6brgo4mv6wki5h1ko",
    "Client-Integrity": "v4.local.7ZrrnooXQcthcRstRJRoTF5ZQM4_Xsjnsej48s_c4SQ9n4ZKW_LRp-ve6C1xle7TGhfqKGW_ESWKgeCK1lpm0XkRqYtaNczig4Qr2Z2pl2u9Nv0EjVoZX3SG8J4VRQdjfC-A2HKU3uMLcmTS599l65HAKbRdqI8jphweCPKBAYZGjwI6awTyMITHkgDWMaKnlRYak8f4fZevo7Z38XWHczHg4wuMOaJsYw34LmDqX63huh1CJ2Hdzrfs7uQWxXP65ipdHRSIKuG1lXDWvyvUBU1dgkMulMIzMNCayxld5a691zdKdiSwuZcF19CCMgq8zkZ7XzAizsp3NBSKA5qMtRjHUVbrs0ZBv1zHm6ucHoEtd_3qBq1mOL1xdNVvkfV2aKxgQWEtwCrPkM4qtqBly0KB5YK67JUA-sFQTJTZXXaH6muqt55nG0CaIiO3oFvbwh-dUhAXgB_0Rprs",
    "Client-Session-Id": "af8dd91c709c4c0f",
    "Client-Version": "2265f4c3-67fb-45cd-ad61-9773af6d3937",
    "Content-Type": "text/plain;charset=UTF-8",
    "Origin": "https://www.twitch.tv",
    "Referer": "https://www.twitch.tv/",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0",
    "X-Device-Id": "wUKZZGUfoBqtbd9Nkbt2KtJMcqxCWDTj"
}
payload = {
    "operationName": "ViewerDropsDashboard",
    "variables": {
        "fetchRewardCampaigns": True
    },
    "extensions": {
        "persistedQuery": {
            "version": 1,
            "sha256Hash": "d9cae7761dafab85908c85e6683cb4201b449e66ac3bb5e894f15ff12aeafaa7"
        }
    }
}
url="https://gql.twitch.tv"
index="/"+"gql"
response=requests.post(url+index,json=payload,headers=headers)
data=response.json()
#print(data)
#print(response.status_code)   # 看状态码
#print(response.text) 
campaigns = data["data"]["currentUser"]["dropCampaigns"]

print(f"{'名称':<40} {'游戏':<20} {'状态':<8} {'结束时间'}")
print("-" * 100)

for c in campaigns:
    name = c.get("name", "未知")
    game = c.get("game", {}).get("displayName", "未知")
    status = c.get("status", "未知")
    end_at = c.get("endAt", "未知")[:10]  # 只取日期部分
    
    print(f"{name:<40} {game:<20} {status:<8} {end_at}")

print("-" * 100)
print(f"共 {len(campaigns)} 个活动")

