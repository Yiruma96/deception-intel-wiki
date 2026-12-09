import json
from pathlib import Path

root = Path(r"C:\my_huawei\端安全检测智能体\诱骗类调研wiki")

mf_p = root / "corpus" / "manifest.json"
mf = json.loads(mf_p.read_text(encoding="utf-8"))
existing_urls = {s.get("url") for s in mf.get("sources", [])}
new_sources = [
    ("https://www.humansecurity.com/learn/blog/satori-threat-intelligence-disruption-badbox-2-0/", "HUMAN Security: BADBOX 2.0 Disruption", "高危权限诱导"),
    ("https://www.fbi.gov/investigate/cyber/alerts/2025/home-internet-connected-devices-facilitate-criminal-activity", "FBI PSA I-060525: BadBox 2.0 Home IoT Botnet", "高危权限诱导"),
    ("https://zimperium.com/blog/konfety-returns-classic-mobile-threat-with-new-evasion-techniques", "Zimperium: Konfety Malformed ZIP Evil Twin Ad Fraud", "高危权限诱导"),
    ("https://zimperium.com/blog/mishing-in-motion-uncovering-the-evolving-functionality-of-fakecall-malware", "Zimperium: FakeCall Default Dialer Redirection", "高危权限诱导"),
    ("https://securelist.com/mobile-threat-report-2024/115494/", "Kaspersky Securelist: Mobile Threat Landscape 2024 (USSD/SMS)", "密码框诱导"),
    ("https://www.proofpoint.com/us/blog/threat-insight/latrodectus-spider-bytes-ice", "Proofpoint: Latrodectus Replacement for IcedID", "ClickFix命令诱导"),
    ("https://www.trendmicro.com/en/research/24/l/darkgate-malware.html", "Trend Micro: Microsoft Teams Vishing Facilitating DarkGate", "高危权限诱导"),
    ("https://www.elastic.co/security-labs/threat-command/pikabot-i-choose-you", "Elastic Security Labs: Pikabot Loader Analysis", "高危权限诱导"),
    ("https://www.proofpoint.com/us/blog/threat-insight/bumblebee-buzzes-back-black", "Proofpoint: Bumblebee Voicemail Resurgence", "高危权限诱导"),
    ("https://www.fbi.gov/news/press-releases/cryptocurrency-and-ai-scams-bilk-americans-of-billions", "FBI 2025 IC3: $7.2B Crypto Investment Fraud", "金融欺诈"),
    ("https://www.npa.go.jp/bureau/safetylife/sos47/case/sns-romance/investment/", "日本警察厅 SOS47：SNS 型名人投资诈骗实录", "金融欺诈"),
    ("https://www.yomiuri.co.jp/national/20260803-GYT1T00139/", "读卖新闻：日本 2026 上半年 SNS 投资诈骗损失 797.9 亿日元", "金融欺诈"),
    ("https://consumer.ftc.gov/consumer-alerts/2024/07/avoiding-rental-listing-scams", "FTC: Avoiding Rental Listing Scams", "金融欺诈"),
    ("https://hqtime.huanqiu.com/article/4RIvQpV9m5p", "环球网/杭州上城公安：假房东偷记门锁密码骗意向金", "金融欺诈"),
    ("https://news.hsw.cn/system/2026/0622/1938394.shtml", "华商网：18 岁女孩闲鱼卖平板母亲 21 万治病钱被远程转走", "金融欺诈"),
    ("https://jtgl.beijing.gov.cn/jgj/lszt/659722/10897626/10897867/index.html", "北京交管反诈：杀猪盘网络交友诱导赌博话术", "金融欺诈"),
    ("https://www.zjjcy.gov.cn/art/2024/8/17/art_31_201999.html", "浙江检察网：免费送 POS 机激活费诈骗 7,000 人 270 万案", "金融欺诈"),
    ("https://zimperium.com/blog/your-mobile-app-their-playground-the-dark-side-of-the-virtualization", "Zimperium: GodFather 2025 Virtualization Host Banking Trojan", "高危权限诱导"),
    ("https://www.threatfabric.com/blogs/crocodilus-mobile-malware-evolving-fast-going-global", "ThreatFabric: Crocodilus Mobile Malware Going Global", "密码框诱导"),
    ("https://securelist.com/sparkcat-stealer-in-app-store-and-google-play/115385/", "Kaspersky Securelist: SparkCat OCR Stealer in App Store & Play", "高危权限诱导"),
    ("https://www.ibm.com/think/insights/pixpirate-back-spreading-via-whatsapp", "IBM Trusteer: PixPirate Spreading via WhatsApp", "高危权限诱导"),
    ("https://www.nccgroup.com/research/android-malware-vultur-expands-its-wingspan/", "NCC Group: Vultur Fake McAfee Security Hybrid Smishing", "高危权限诱导"),
    ("https://www.threatfabric.com/blogs/android-banking-trojan-chameleon-is-back-in-action", "ThreatFabric: Chameleon Bypassing Biometric Authentication", "高危权限诱导"),
    ("https://www.cleafy.com/cleafy-labs/bingomod-the-new-android-rat-that-steals-money-and-wipes-data", "Cleafy: BingoMod RAT Steals Money and Wipes Data", "高危权限诱导"),
    ("https://www.threatfabric.com/blogs/brokewell-do-not-go-broke-by-new-banking-malware", "ThreatFabric: Brokewell Cookie Dumping & Overlay Banker", "密码框诱导"),
    ("https://www.threatfabric.com/blogs/octo2-european-banks-already-under-attack-by-new-malware-variant", "ThreatFabric: Octo2 European Banking Malware", "高危权限诱导"),
    ("https://www.group-ib.com/blog/goldfactory-ios-trojan/", "Group-IB: GoldPickaxe First iOS Facial Recognition Trojan", "高危权限诱导"),
    ("http://www.scio.gov.cn/xwfb/dfxwfb/gssfbh/gs_13853/202601/t20260106_944973.html", "国新办/甘肃公安：冒充客服诈骗单案损失 89.7 万元通报", "金融欺诈"),
    ("https://www.chinanews.com/sh/2025/04-02/10393123.shtml", "央视/中新网：兼职打字员侧载 HEKR 刷单顺风车送现拦截", "金融欺诈"),
    ("http://epaper.legaldaily.com.cn/fzrb/content/20240313/Articel06002GN.htm", "法治日报：重庆涪陵 2.2 亿元微信减肥诈骗 142 人获刑", "金融欺诈"),
    ("http://sc.people.com.cn/n2/2025/1217/c345167-41444887.html", "人民网/四川教育考试院：考研 VIP 包过费 300 余万专案", "金融欺诈"),
    ("https://www.ftc.gov/news-events/data-visualizations/data-spotlight/2024/09/bitcoin-atms-payment-portal-scammers", "FTC: Bitcoin ATMs Payment Portal for Scammers ($65M H1 2024)", "金融欺诈"),
    ("https://www.ftc.gov/business-guidance/blog/2024/02/love-stinks-when-scammer-involved", "FTC: $1.14B Reported Romance Scam Losses", "金融欺诈"),
    ("https://www.ic3.gov/PSA/2024/PSA240412", "FBI IC3: Road Toll Collection Smishing Alert", "密码框诱导"),
]
for u, t, trk in new_sources:
    if u not in existing_urls:
        mf["sources"].append({"id": f"hop20_21_{len(mf['sources'])+1}", "url": u, "title": t, "track": trk, "fetched_at": "2026-12-04"})
        existing_urls.add(u)
mf_p.write_text(json.dumps(mf, ensure_ascii=False, indent=2), encoding="utf-8")

fp = root / "corpus" / "frontier.json"
fr = json.loads(fp.read_text(encoding="utf-8"))
fr["current_hop"] = 22
fr["total_events"] = 209
fr["next_hop22_queue"] = [
    "Hop 22A: 10 Global Families (Scattered Spider, Fake PDF Converter Sites, Hook v3, ERMAC v3, Coper, CraxsRAT/SpyMax, Mamont, Sturnus/Herodotus, NGate/SuperCard X, PhantomCard)",
    "Hop 22B: 10 Regional & CN Fraud Cases (HK White Knight, SG Fake Friend Call, TW 165 Line Stock, CN Express Double-Claim, CN Utility Smishing, CN Fake eCNY, CN Fake Friend Flight, AU Scamwatch, India Digital Arrest)"
]
fp.write_text(json.dumps(fr, ensure_ascii=False, indent=2), encoding="utf-8")

lp = root / "wiki" / "log.md"
lt = lp.read_text(encoding="utf-8")
log_entry = "\n- **2026-12-04（Hop 20–21 突破 200 篇里程碑 · 209 篇事件）**：单次合批新增 **31 篇**独立细粒度事件档案（涵盖 `BadBox 2.0`、`Konfety`、`FakeCall`、非洲 USSD 钱包、`Latrodectus`、`DarkGate`、`Pikabot`、`Bumblebee`、`GodFather` 虚拟化宿主、`Crocodilus`、`SparkCat`、`PixPirate`、`Vultur`、`Chameleon`、`BingoMod`、`Brokewell`、`Octo2`、`GoldPickaxe` AI 换脸 KYC 绕过，以及美日欧 72 亿美元加密杀猪盘、日本 797 亿日元 LINE 名人广告、美国 BTM 扫码存现、E-ZPass 过路费短信、重庆 2.2 亿微信减肥案、象山 7,000 人 POS 机案等），全库正式突破 **209 篇真实事件档案**（**561+ 篇**一手信源，62 份直接挂载样本），并已无缝启动 Hop 22 并行探测。\n"
if "209 篇事件" not in lt:
    lp.write_text(lt.rstrip() + log_entry, encoding="utf-8")
print("Updated Hop 20+21 manifest, frontier, and log.md!")
