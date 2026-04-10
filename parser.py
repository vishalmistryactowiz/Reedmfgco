from curl_cffi import requests
from lxml import html
import json

cookies = {
    "FluentLocale": "en_US",
    "PHPSESSID": "druev9kt8mmiu2m8cp3tlqo4pb",
    "_fbp": "fb.1.1775798504425.626178282292389951",
    "_gid": "GA1.2.927411226.1775798506",
    "_gcl_au": "1.1.1143361045.1775798506",
    "_hjSession_5304869": "eyJpZCI6ImE5NTNiYTBlLWZmMzgtNGFkYy04NzI1LTdkMGU1ZTBjMDhjMiIsImMiOjE3NzU3OTg1MDYwMjIsInMiOjAsInIiOjAsInNiIjowLCJzciI6MCwic2UiOjAsImZzIjoxLCJzcCI6MX0=",
    "_uetsid": "2b62a360349d11f19fd323ae4b134dd7",
    "_uetvid": "2b62eba0349d11f1ac729b86828741f8",
    "_clck": "1ybyij3%5E2%5Eg53%5E0%5E2291",
    "_clsk": "1vjfpjo%5E1775799480066%5E2%5E1%5El.clarity.ms%2Fcollect",
    "_ga": "GA1.2.1188852243.1775798506",
    "_hjSessionUser_5304869": "eyJpZCI6ImFjZTNjZDE2LWM1ZmItNTY1MC05ZDRkLTgyZjI0OTljOWM5OCIsImNyZWF0ZWQiOjE3NzU3OTg1MDYwMTksImV4aXN0aW5nIjp0cnVlfQ==",
    "_ga_ZD3C0ECDTL": "GS2.1.s1775798505$o1$g1$t1775799672$j60$l0$h935088054",
    "OptanonAlertBoxClosed": "2026-04-10T05:41:12.126Z",
    "OptanonConsent": "isGpcEnabled=0&datestamp=Fri+Apr+10+2026+11%3A11%3A12+GMT%2B0530+(India+Standard+Time)&version=202311.1.0&browserGpcFlag=0&isIABGlobal=false&hosts=&landingPath=NotLandingPage&groups=C0004%3A1%2CC0002%3A1%2CC0003%3A1%2CC0001%3A1",
    "_gat_UA-3351713-1": "1",
}

headers = {
    "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "accept-language": "en-US,en;q=0.9",
    "cache-control": "max-age=0",
    "priority": "u=0, i",
    "sec-ch-ua": '"Google Chrome";v="147", "Not.A/Brand";v="8", "Chromium";v="147"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"',
    "sec-fetch-dest": "document",
    "sec-fetch-mode": "navigate",
    "sec-fetch-site": "none",
    "sec-fetch-user": "?1",
    "upgrade-insecure-requests": "1",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36",
}

def parser(url):
    response = requests.get(url,headers=headers,cookies=cookies,impersonate="chrome136",timeout=30)
    tree = html.fromstring(response.text)
    product_name = tree.xpath('normalize-space(//div[@class="title"]/h1)')
    product_img = tree.xpath('//ul[contains(@class,"slides")]//img/@src')
    images = []
    image_base_url ="https://www.reedmfgco.com"
    for img in product_img:
        image = image_base_url+img
        images.append(image)
    features = [x.strip() for x in tree.xpath("//div[@class='copy']//ul/li/text()") if x and x.strip()]

    items = []
    for i in tree.xpath("//tbody/tr"):
        catalog_no = i.xpath('normalize-space(./td[contains(@class, "catalogno")])')
        item_id = i.xpath('normalize-space(./td[2])')

        if not catalog_no or not item_id:
            continue

        row = {
            "catalog_no": catalog_no,
            "item_code": item_id,
            "specifications": {
                "capacity_od": {
                    "actual_od_in": i.xpath("normalize-space(./td[3])"),
                    "actual_od_mm": i.xpath("normalize-space(./td[4])"),
                },
                "cutter_wheel": i.xpath("normalize-space(./td[5])"),
                "application": [x.strip() for x in i.xpath("normalize-space(./td[6])").split(",") if x.strip()],
                "length": {
                    "in": i.xpath("normalize-space(./td[7])"),
                    "mm": i.xpath("normalize-space(./td[8])"),
                },
                "weight": {
                    "lbs": i.xpath("normalize-space(./td[9])"),
                    "Kg": i.xpath("normalize-space(./td[10])"),
                },
            },
        }
        items.append(row)

    result = {
        "product_name": product_name,
        "product_image": images,
        "product_features": features,
        "items": items,
    }
    with open("output.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=4, ensure_ascii=False)

    return result
