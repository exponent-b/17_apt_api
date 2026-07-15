import requests
import xml.etree.ElementTree as ET
import os 
from dotenv import load_dotenv

# .env파일 
load_dotenv()

def fetch_apt_trade(LAWD_CD, DEAL_YMD):

    serviceKey = os.getenv("serviceKey")
    print(serviceKey)

    LAWD_CD = "27260"
    DEAL_YMD = "202606"

    serviceKey = serviceKey ## git에 올리지 말 것
    url = "https://apis.data.go.kr/1613000/RTMSDataSvcAptTrade/getRTMSDataSvcAptTrade"

    params = {
        "serviceKey" : serviceKey,
        "LAWD_CD" : LAWD_CD,
        "DEAL_YMD" : DEAL_YMD
    }

    response = requests.get(url, params= params)

    # rint(response.content)

    root = ET.fromstring(response.content)

    items = root.findall("./body/items/item")
    # print(items)
    # print(len(items))

    result = []
    for item in items:
        row = {}
        for child in item:
            row[child.tag] = child .text

        result.append(row)

    return result