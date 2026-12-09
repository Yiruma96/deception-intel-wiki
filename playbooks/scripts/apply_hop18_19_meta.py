import json
from pathlib import Path

root = Path(r"C:\my_huawei\端安全检测智能体\诱骗类调研wiki")

mf_p = root / "corpus" / "manifest.json"
mf = json.loads(mf_p.read_text(encoding="utf-8"))
existing_urls = {s.get("url") for s in mf.get("sources", [])}
new_sources = [
    ("https://www.microsoft.com/en-us/security/blog/2025/05/21/lumma-stealer-breaking-down-the-delivery-techniques-and-capabilities-of-a-prolific-infostealer/", "Microsoft: Lumma Stealer Delivery Techniques & 394K Infections", "ClickFix命令诱导"),
    ("https://unit42.paloaltonetworks.com/vidar-stealer-xmrig-miner-campaign-analysis/", "Unit 42: Vidar Stealer Code Signing Abuse & File Inflation", "ClickFix命令诱导"),
    ("https://www.zscaler.com/jp/blogs/security-research/deepseek-lure-using-captchas-spread-malware", "Zscaler: DeepSeek Lure Using CAPTCHAs to Spread Vidar", "ClickFix命令诱导"),
    ("https://www.eset.com/blog/en/research/life-crooked-redline-analyzing-infamous-infostealers-backend/", "ESET: RedLine Infostealer Backend Analysis", "高危权限诱导"),
    ("https://security.googlecloudcommunity.com/community-blog-42/finding-malware-unveiling-recordstealer-with-google-security-operations-3901", "Google SecOps: Unveiling Raccoon Stealer v2", "高危权限诱导"),
    ("https://www.microsoft.com/en-us/security/blog/2026/06/24/stealc-and-amadey-breaking-down-infostealers-and-the-cybercrime-services-that-deliver-them/", "Microsoft: StealC & Amadey Disruption Analysis", "ClickFix命令诱导"),
    ("https://www.proofpoint.com/us/blog/threat-insight/threat-actor-abuses-cloudflare-tunnels-deliver-rats", "Proofpoint: Cloudflare Tunnels Delivering AsyncRAT & XWorm", "高危权限诱导"),
    ("https://www.proofpoint.com/us/blog/threat-insight/security-brief-venomrat-defanged", "Proofpoint: VenomRAT Defanged in Operation Endgame", "高危权限诱导"),
    ("https://www.fortinet.com/blog/threat-research/the-ttf-trap-a-global-campaign-of-a-low-detection-lua-loader", "FortiGuard: The TTF Trap Lua Loader Delivering XWorm", "高危权限诱导"),
    ("https://unit42.paloaltonetworks.com/malicious-payloads-as-bitmap-resources-hide-net-malware/", "Unit 42: Remcos RAT Hidden in Bitmap Resources", "高危权限诱导"),
    ("https://www.sentinelone.com/blog/xloaders-latest-trick-new-macos-variant-disguised-as-signed-officenote-app/", "SentinelOne: macOS XLoader Signed OfficeNote App", "密码框诱导"),
    ("https://m.gmw.cn/2025-12/17/content_1304268063.htm", "光明网/中国消防：冒充消防队采购 7 万元佛跳墙诈骗", "金融欺诈"),
    ("http://www.fjjn.gov.cn/ztzl/xyxxztzl/202403/t20240304_2005535.htm", "福建泉州反诈：假冒客服注销微粒贷降息诈骗预警", "金融欺诈"),
    ("https://gaj.wuhan.gov.cn/jmzx/jfts/202504/t20250423_2571756.html", "武汉市公安局：防范京东 E 卡购买兑换跨境电商新型骗局", "金融欺诈"),
    ("https://www.scfzbs.com/sd/202507/83077215.html", "四川省消委会：零基础配音月入过万培训贷消费警示", "金融欺诈"),
    ("https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf", "FBI IC3 2025 Annual Internet Crime Report", "金融欺诈"),
    ("https://www.ukfinance.org.uk/news-and-insight/press-release/fraud-report-2026-press-release", "UK Finance 2026 Annual Fraud Report (£576.4M APP Fraud)", "金融欺诈"),
    ("https://ag.ny.gov/press-release/2025/attorney-general-james-sues-company-behind-zelle-enabling-widespread-fraud", "NY Attorney General: Zelle $1B+ Induced Fraud Lawsuit", "金融欺诈"),
    ("https://www.ftc.gov/news-events/data-visualizations/data-spotlight/2024/12/paying-get-paid-gamified-job-scams-drive-record-losses", "FTC Data Spotlight: Gamified Job Task Scams $220M+ Losses", "金融欺诈"),
    ("https://www.eset.com/blog/en/home-topics/device-protection/flubot-android-logistics-scam/", "ESET: FluBot Impersonates Logistics Companies", "高危权限诱导"),
    ("https://www.cleafy.com/cleafy-labs/medusa-reborn-a-new-compact-variant-discovered", "Cleafy: Medusa Reborn Compact Variant Analysis", "高危权限诱导"),
    ("https://www.recordedfuture.com/research/rhadamanthys-stealer-adds-innovative-ai-feature-version", "Recorded Future: Rhadamanthys v0.7.0 AI OCR Seed Theft", "ClickFix命令诱导"),
    ("https://unit42.paloaltonetworks.com/atomic-macos-amos-stealer-activity/", "Unit 42: Atomic macOS Stealer (AMOS) Activity", "密码框诱导"),
    ("https://research.checkpoint.com/2025/banshee-macos-stealer-that-stole-code-from-macos-xprotect/", "Check Point: Banshee macOS Stealer Stealing XProtect Code", "密码框诱导"),
    ("https://www.jamf.com/blog/signed-and-stealing-uncovering-new-insights-on-odyssey-infostealer/", "Jamf Threat Labs: Apple-Notarized Odyssey Infostealer", "密码框诱导"),
    ("https://www.mcafee.com/blogs/other-blogs/mcafee-labs/spyloan-a-global-threat-exploiting-social-engineering/", "McAfee Labs: SpyLoan Predatory Lending Surge", "金融欺诈"),
    ("https://www.tongren.gov.cn/2024/0811/322663.shtml", "铜仁碧江公安：假冒微信百万医疗保险侧载方圆间案", "金融欺诈"),
    ("https://news.cctv.com/2026/11/29/ARTIvnIqx8rvfFHtHOEBMmt9261128.shtml", "央视网：线上刷单诱骗购 110 克黄金草丛交车手专案", "金融欺诈"),
    ("https://news.cctv.com/2025/12/21/ARTImAZDqcWdrs8bbHmspx9L251221.shtml", "央视网：AI 培训 15 天赚 264 万专坑老人查处案", "金融欺诈"),
    ("http://www.legaldaily.com.cn/Rule_of_Law_in_Guizhou/cotent/2025-08/29/content_9246245.html", "法治网：假京东客服钉钉软件助手骗 10 万追赃案", "金融欺诈"),
    ("https://news.cnr.cn/native/gd/kx/20260610/t20260610_527656143.shtml", "央广网：黄石七旬夫妇遭假公检法骗 25 万养老金案", "金融欺诈"),
    ("https://www.chinanews.com.cn/sh/2025/08-04/10458656.shtml", "中新网：温州女子轻信代抢演唱会门票被骗 19 万", "金融欺诈"),
    ("https://tv.cctv.com/2024/02/25/VIDEHnb6PQswf3KOmnvCwljr240225.shtml", "CCTV：西安财务接 AI 换脸老板视频通话转账 186 万", "金融欺诈"),
    ("http://legalinfo.moj.gov.cn/zhfxfzzx/fzzxyw/202506/t20250620_521303.html", "司法部/公安部刑侦局：20 个防诈关键词与民族资产解冻警示", "金融欺诈"),
]
for u, t, trk in new_sources:
    if u not in existing_urls:
        mf["sources"].append({"id": f"hop18_19_{len(mf['sources'])+1}", "url": u, "title": t, "track": trk, "fetched_at": "2026-12-04"})
        existing_urls.add(u)
mf_p.write_text(json.dumps(mf, ensure_ascii=False, indent=2), encoding="utf-8")

fp = root / "corpus" / "frontier.json"
fr = json.loads(fp.read_text(encoding="utf-8"))
fr["current_hop"] = 20
fr["total_events"] = 178
fr["next_hop20_queue"] = [
    "Hop 20A: 10 Global High-Risk Families (BadBox 2.0, Konfety, FakeCall, M-Pesa/OPay APK, Latrodectus, DarkGate, Pikabot, Bumblebee, Scattered Spider Helpdesk Vishing, Malicious Chrome/Edge PDF Converters)",
    "Hop 20B: 10 Cross-Platform Financial Fraud Cases (PigButchering-MT5, JP/KR-LINE-Celebrity, Airbnb-Rental, IdleFish-Luxury-Recycle, Matchmaking-Gambling, Fake-POS-Deposit, Express-Double-Claim, Fake-Utility-Bill, Fake-eCNY, Fake-Friend-Flight-Transfer)"
]
fp.write_text(json.dumps(fr, ensure_ascii=False, indent=2), encoding="utf-8")

lp = root / "wiki" / "log.md"
lt = lp.read_text(encoding="utf-8")
log_entry = "\n- **2026-12-04（Hop 18–19 三十二案超大规模合批 · 178 篇事件）**：单次合批新增 10 个主流桌面窃密/远控家族、7 个跨端高危移动/macOS 窃密与掠夺借贷家族（`FluBot`、`EventBot`、`Medusa Reborn`、`Rhadamanthys`、`AMOS`、`Odyssey/Banshee`、`SpyLoan`）及 15 起国内外跨平台金融欺诈独立专案（欧美 Geek Squad 退款、Safe Account APP 欺诈、Task Scam USDT 负余额，以及国内 AI 换脸 186 万、假演唱会转票 19 万、百万扶贫金 328 万红头文件、假京东金融/微粒贷、京东 E 卡卡密、草丛交金车手、AI 培训贷等），全库达 **178 篇事件档案**（**527+ 篇**一手信源，62 份挂载样本），已无缝派发 Hop 20 两路二十案并行探测直冲 200 篇里程碑。\n"
if "178 篇事件" not in lt:
    lp.write_text(lt.rstrip() + log_entry, encoding="utf-8")
print("Updated Hop 18+19 manifest, frontier, and log.md!")
