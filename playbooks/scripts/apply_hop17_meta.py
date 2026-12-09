import json
from pathlib import Path

root = Path(r"C:\my_huawei\端安全检测智能体\诱骗类调研wiki")

mf_p = root / "corpus" / "manifest.json"
mf = json.loads(mf_p.read_text(encoding="utf-8"))
existing_urls = {s.get("url") for s in mf.get("sources", [])}
new_sources = [
    ("https://zimperium.com/blog/expanding-the-investigation-deep-dive-into-latest-trickmo-samples", "Zimperium: Deep Dive into Latest TrickMo Samples", "密码框诱导"),
    ("https://www.threatfabric.com/blogs/new-trickmo-variant-device-take-over-malware-targeting-banking-fintech-wallet-auth-app", "ThreatFabric: New TrickMo Variant Device Take Over", "密码框诱导"),
    ("https://www.cleafy.com/cleafy-labs/a-new-trickmo-saga-from-banking-trojan-to-victims-data-leak", "Cleafy: A New TrickMo Saga", "密码框诱导"),
    ("https://www.cleafy.com/cleafy-labs/toxicpanda-a-new-banking-trojan-from-asia-hit-europe-and-latam", "Cleafy: ToxicPanda Banking Trojan", "高危权限诱导"),
    ("https://zimperium.com/blog/the-toxicpanda-never-sleeps-toxicpanda-2.0-prepares-its-next-strike-on-mobile", "Zimperium: ToxicPanda 2.0 Wireless Debugging & 349 Targets", "高危权限诱导"),
    ("https://www.bitsight.com/blog/toxicpanda-android-banking-malware-2025-study", "Bitsight: ToxicPanda 2025 Study", "高危权限诱导"),
    ("https://www.threatfabric.com/blogs/double-trouble-in-latam", "ThreatFabric: BrasDex Brazilian ATS Android Banker", "高危权限诱导"),
    ("https://cyble.com/blog/goatrat-android-banking-trojan-variant-targeting-brazilian-banks/", "Cyble: GoatRAT Brazilian Banking Trojan", "高危权限诱导"),
    ("https://www.threatfabric.com/blogs/anatsa-trojan-returns-targeting-europe-and-expanding-its-reach", "ThreatFabric: Anatsa / TeaBot Returns Targeting Europe", "高危权限诱导"),
    ("https://www.zscaler.com/jp/blogs/security-research/technical-analysis-anatsa-campaigns-android-banking-malware-active-google", "Zscaler: Anatsa Campaigns in Google Play", "高危权限诱导"),
    ("https://www.bitdefender.com/en-us/blog/labs/android-sharkbot-droppers-on-google-play-underlines-platforms-security-needs", "Bitdefender: Android SharkBot Droppers on Google Play", "高危权限诱导"),
    ("https://www.threatfabric.com/blogs/xenomorph-v3-a-new-variant-with-ats-targeting-more-than-400-institutions", "ThreatFabric: Xenomorph v3 Targeting 400+ Institutions", "高危权限诱导"),
    ("https://cyble.com/blog/hydra-android-malware-distributed-via-play-store/", "Cyble: Fake Document Manager Downloading Hydra", "高危权限诱导"),
    ("https://www.cleafy.com/cleafy-labs/nexus-a-new-android-botnet", "Cleafy: Nexus Android Banking Botnet", "密码框诱导"),
    ("https://cyble.com/blog/nexus-the-latest-android-banking-trojan-with-sova-connections/", "Cyble: Nexus & SOVA Connections", "密码框诱导"),
    ("http://wap.jcgov.gov.cn/bsfw/bmts/202504/t20250402_2124133.shtml", "公安部刑侦局：抖音客服来电邀请屏幕共享诈骗多案通报", "金融欺诈"),
    ("http://www.news.cn/legal/20250710/4fc84c9992ed412a86ee16d3a6444f35/c.html", "新华网：回拨快递电话陷入百万保障骗局被盗几十万", "金融欺诈"),
    ("https://gaj.beijing.gov.cn/xxfb/fjjx/202607/t20260731_4803659.html", "北京市公安局：网约车跨省运金案警民接力拦截", "金融欺诈"),
    ("http://bj.news.cn/20260814/badc1bd248454fb1890dc79921d5fad0/c.html", "新华网：北京警方打掉 73 个涉诈运金车队拦截黄金 19.43 公斤", "金融欺诈"),
    ("https://bj1zy.bjcourt.gov.cn/article/detail/2026/10/id/9517825.shtml", "北京一中院：机票退改签航讯通/云会议黑屏盗转双案警示", "金融欺诈"),
    ("https://www.sz.gov.cn/hdjl/ywzsk/gaj/xz/content/post_12744249.html", "深圳市公安局：机票退改签客服电话诈骗解析", "金融欺诈"),
    ("https://gat.fujian.gov.cn/ztzl/fjjffpzxrx/dxal/202609/t20260921_7216267.htm", "福建省公安厅：开学季假班主任潜入家长群收校服费案", "金融欺诈"),
    ("https://gaj.wuhan.gov.cn/jmzx/ttxw/202609/t20260930_2856168.html", "武汉市公安局：十余分钟三十余家长被骗高仿班主任案", "金融欺诈"),
    ("https://www.bjchy.gov.cn/xychy/xxgs/xyfxts/4028805a8732ef2d018735bc3ebb025a.html", "朝阳区政府转泉州反诈：假冒大鹏/尚德退费侧载大鹏金办被骗 15 万", "金融欺诈"),
    ("https://news.cctv.com/2024/01/19/ARTItXLjaJ5EXZ7pnTmhCxgE240119.shtml", "央视网：中消协警示买国库券退培训费连环诈骗", "金融欺诈"),
    ("http://chinapeace.gov.cn/chinapeace/c100053/2024-07/11/content_12736291.shtml", "中国长安网：十堰公诉 25 人车门涉黄小卡片案追赃超千万", "金融欺诈"),
    ("https://gaj.huaibei.gov.cn/jwzx/jfts/58061157.html", "淮北市公安局：同城约炮+刷单激活会员诈骗警示", "金融欺诈"),
    ("https://www.hn.chinanews.com.cn/news/zfqy/2026/0109/521827.html", "中新网湖南：长沙假老板拉财务工作群转出 100 万全额止付案", "金融欺诈"),
    ("https://ga.sz.gov.cn/JMHD/YWZSK/XJGL_ZS/content/post_12975832.html", "深圳市公安局：财务被假老板骗走 500 万手法解析", "金融欺诈"),
    ("https://fgw.changde.gov.cn/slzq/ztzl1__zhdt/ztzl/fzzl/content_78183713", "常德发改委：陌生快递刮奖卡真送牛奶刷单+线下送现金 26 万案", "金融欺诈"),
    ("https://news.cctv.com/2025/11/24/ARTIJyicFt6xsWfPscsyHU4x251123.shtml", "央视网：警惕陌生快递内藏中奖卡/蟹卡/水果提货卡诈骗", "金融欺诈"),
]
for u, t, trk in new_sources:
    if u not in existing_urls:
        mf["sources"].append({"id": f"hop17_{len(mf['sources'])+1}", "url": u, "title": t, "track": trk, "fetched_at": "2026-12-04"})
        existing_urls.add(u)
mf_p.write_text(json.dumps(mf, ensure_ascii=False, indent=2), encoding="utf-8")

fp = root / "corpus" / "frontier.json"
fr = json.loads(fp.read_text(encoding="utf-8"))
fr["current_hop"] = 18
fr["total_events"] = 146
fr["next_hop18_queue"] = [
    "Hop 18A: 10 Desktop Infostealer & RAT Deception Families (Lumma, Vidar, RedLine, Raccoon, StealC, AsyncRAT, VenomRAT, XWorm, Remcos, FormBook)",
    "Hop 18B: 10 Global & CN Cross-Platform Fraud Archetypes (GiftCard-Wash, Fake-Military-Purchase, Campus-Loan-Cancel, PigButchering-MT5, GeekSquad-Refund, Bank-APP-SafeAccount, Task-Scam-USDT, JP/KR-Celebrity-LINE-Ad)"
]
fp.write_text(json.dumps(fr, ensure_ascii=False, indent=2), encoding="utf-8")

lp = root / "wiki" / "log.md"
lt = lp.read_text(encoding="utf-8")
log_entry = "\n- **2026-12-04（Hop 17 二十案高密度提速 · 146 篇事件）**：新增 10 个独立 Android 银行/无障碍木马家族（`TrickMo`、`ToxicPanda 2.0`、`BrasDex`、`GoatRAT`、`TeaBot/Anatsa`、`SharkBot`、`Xenomorph v3`、`Hydra`、`Nexus`、`Sova v5`）与 9 起国内跨平台金融欺诈独立专案（假抖音百万保障、网约车运黄金洗钱、假机票退改签、假班主任进家长群、假教培退费买国库券、色情小卡片刷单、假老板拉财务小群、陌生快递刮奖卡、假个税退税），全库跃升至 **146 篇事件档案**（**493+ 篇**一手信源，62 份挂载样本），并已自动派发 Hop 18 两路二十案并行探测。\n"
if "146 篇事件" not in lt:
    lp.write_text(lt.rstrip() + log_entry, encoding="utf-8")
print("Updated Hop 17 manifest, frontier, and log.md!")
