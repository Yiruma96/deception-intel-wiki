import json
from pathlib import Path

root = Path(r"C:\my_huawei\端安全检测智能体\诱骗类调研wiki")

mf_p = root / "corpus" / "manifest.json"
mf = json.loads(mf_p.read_text(encoding="utf-8"))
existing_urls = {s.get("url") for s in mf.get("sources", [])}
new_sources = [
    ("https://www.paloaltonetworks.com/blog/security-operations/glassworm-first-self-propagating-worm-using-invisible-code-hits-openvsx-marketplace/", "Palo Alto / Koi Security: GlassWorm Wave 1 OpenVSX Invisible Code Worm", "高危权限诱导"),
    ("https://www.paloaltonetworks.com/blog/security-operations/glassworm-wave-5-malicious-mcp-servers/", "Palo Alto / Koi Security: GlassWorm Wave 5 Malicious MCP Servers & 72+ Extensions", "高危权限诱导"),
    ("https://thehackernews.com/2026/01/malicious-vs-code-ai-extensions-with-15.html", "The Hacker News / Koi Security: MaliciousCorgi 1.5M Install VS Code AI Extensions", "高危权限诱导"),
    ("https://cursor.com/blog/claude-code-extension-security-notice", "Cursor Official Security Notice: Anthropic.claude-code Extension Incident", "高危权限诱导"),
    ("https://securitylabs.datadoghq.com/articles/mut-9332-malicious-solidity-vscode-extensions/", "Datadog Security Labs: MUT-9332 Malicious Solidity VS Code Extensions", "高危权限诱导"),
    ("https://www.reversinglabs.com/blog/malicious-vs-code-fake-image", "ReversingLabs: 19 Malicious VS Code Theme Extensions Fake PNG Loader", "高危权限诱导"),
    ("https://www.bitdefender.com/en-gb/blog/labs/malicious-google-play-apps-bypassed-android-security", "Bitdefender Labs: Vapor 331 Malicious Google Play Apps (60M+ Downloads)", "金融欺诈"),
    ("https://integralads.com/insider/ias-threat-lab-fraud-scheme-fake-android-apps/", "IAS Threat Lab: Vapor Ad-Fraud Scheme Fake Android Apps", "金融欺诈"),
    ("https://www.mcafee.com/blogs/other-blogs/mcafee-labs/malicious-apps-google-play-store-adware-campaign/", "McAfee Labs: Android/RewaFake 1,900+ Impersonation Subscription Scam Apps", "金融欺诈"),
    ("https://news.drweb.com/show/?i=15104&lng=en&c=5", "Dr.Web: Mobile Virus Activity Review 2025 (HiddenAds, FakeAntiVirus, Joker)", "金融欺诈"),
    ("https://news.cctv.com/2026/11/23/ARTILvyi3OwjdyXZvHxT9RYj261123.shtml", "央视网：工信部通报 23 款 APP 及 SDK 信息窗口乱跳转无法关闭", "金融欺诈"),
    ("https://m.cls.cn/detail/1973013", "财联社：2025 央视 3·15 晚会曝光手机抽奖开发票/停车场扫码自动续费套路", "金融欺诈"),
    ("https://drops.scamsniffer.io/scam-sniffer-2025-crypto-phishing-losses-fall-83-to-84-million/", "Scam Sniffer: 2025 Crypto Phishing Annual Report (EIP-7702 & Permit2)", "密码框诱导"),
    ("https://www.slowmist.com/report/2025-Blockchain-Security-and-AML-Annual-Report(CN).pdf", "慢雾 2025 区块链安全年度报告：Inferno 滥用合法 MetaMask EIP-7702 Delegator", "密码框诱导"),
    ("https://research.checkpoint.com/2025/inferno-drainer-reloaded-deep-dive-into-the-return-of-the-most-sophisticated-crypto-drainer/", "Check Point Research: Inferno Drainer Reloaded", "密码框诱导"),
    ("https://blockaid.io/blog/binance-55b-hack-using-advanced-ai-models-blockaid-detects-the-biggest-theft-in-crypto-history", "Blockaid: Binance $6.36B Hack & EIP-7702 Sweeper Analysis", "密码框诱导"),
    ("https://arxiv.org/abs/2512.12174", "arXiv:2512.12174 EIP-7702 Phishing Attack Empirical Study", "密码框诱导"),
    ("https://forklog.com/en/what-is-address-poisoning-and-why-do-victims-send-funds-to-scammers/", "ForkLog: Address Poisoning $50M USDT Theft 12 Minutes After Test Transfer", "密码框诱导"),
    ("https://www.scamsniffer.io/alert/eth/0x61f968d97b91046f0ee488f6e0d6216c978175bfdc5a75b1f5a5995f62093264", "Scam Sniffer Live Alert: $50,059 USDT Address Poisoning", "密码框诱导"),
    ("https://www.yunan.gov.cn/yfyaybj/gkmlpt/content/1/1920/post_1920414.html", "郁南县医疗保障局：识别医保账户失效/骗保冻结诈骗短信", "金融欺诈"),
    ("https://gaj.huaibei.gov.cn/jwzx/jfts/57931954.html", "淮北市公安局：医保账户需升级/二次报销诈骗新套路", "金融欺诈"),
    ("https://www.chinanews.com.cn/sh/2026/06-12/10639084.shtml", "中新网/央视：医保异常来电诱导远控险卷走 189 万养老钱", "金融欺诈"),
    ("https://legal.gmw.cn/2026-11/09/content_39091777.htm", "央视《焦点访谈》/光明网：武汉洪山千万元私域直播免费鉴宝认干妈砸金蛋专案", "金融欺诈"),
    ("https://dfjrjgj.hunan.gov.cn/dfjrjgj/jrbk/jrzs/202605/t20260519_33980125.html", "湖南省地方金融管理局：日照警方摧毁 1,500 万字画高价回购坑老团伙", "金融欺诈"),
    ("https://jx.ifeng.com/c/8wk3FBMJoF7", "凤凰网/南昌日报：南昌警方打掉两个全国 28 省套路拍诈骗团伙", "金融欺诈"),
    ("https://m.gmw.cn/2026-03/09/content_1304370018.htm", "光明网：云南大姚警方揭秘古董免费鉴定高价拍卖骗局", "金融欺诈"),
]
for u, t, trk in new_sources:
    if u not in existing_urls:
        mf["sources"].append({"id": f"hop16_{len(mf['sources'])+1}", "url": u, "title": t, "track": trk, "fetched_at": "2026-12-04"})
        existing_urls.add(u)
mf_p.write_text(json.dumps(mf, ensure_ascii=False, indent=2), encoding="utf-8")

fp = root / "corpus" / "frontier.json"
fr = json.loads(fp.read_text(encoding="utf-8"))
fr["current_hop"] = 17
fr["total_events"] = 127
fr["scale_acceleration_plan"] = "Switch to granular per-family/per-case event files (20-30 new events per batch) to accelerate cleanly toward 1,000+ events."
fr["next_hop17_queue"] = [
    "Hop 17A: 10 Granular Android Banking/Accessibility Malware Families (TrickMo, ToxicPanda, BrasDex, GoatRAT, TeaBot, SharkBot, Xenomorph, Hydra, Nexus, Sova)",
    "Hop 17B: 10 Granular CN Cross-Platform Financial Fraud Cases (Million-Protection, Gold-Courier, Flight-Refund, Fake-Teacher, Tuition-Refund, Porn-Card, Fake-Boss, Scratch-Card, Tax-Refund, ShaZhuPan)"
]
fp.write_text(json.dumps(fr, ensure_ascii=False, indent=2), encoding="utf-8")

lp = root / "wiki" / "log.md"
lt = lp.read_text(encoding="utf-8")
log_entry = "\n- **2026-12-04（Hop 16 细粒度单案拆篇提速 · 127 篇事件）**：新增 `GlassWorm`、`MaliciousCorgi`/假 `Claude Code`/`MUT-9332`、`Vapor` 331 款虚拟显示广告劫持、`Android/RewaFake` 1,900 款订阅欺诈、国内 3·15 手机抽奖与工信部弹窗乱跳转、`EIP-7702` 合法 Delegator 盗币、`Permit2`/地址投毒 5,000 万盗币、假医保局远控盗转 189 万、武汉千万元私域鉴宝砸金蛋、南昌套路拍与日照 1,500 万字画回购等 **10 篇**独立事件档案，全库达 **127 篇**（462 篇信源，62 份挂载样本），并已启动 Hop 17 二十案高密度并行探测向千篇冲刺。\n"
if "127 篇事件" not in lt:
    lp.write_text(lt.rstrip() + log_entry, encoding="utf-8")
print("Updated Hop 16 manifest, frontier, and log.md!")
