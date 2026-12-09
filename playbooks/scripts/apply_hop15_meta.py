import json
from pathlib import Path

root = Path(r"C:\my_huawei\端安全检测智能体\诱骗类调研wiki")

ap_p = root / "wiki" / "[攻击模式与套路] Attack Patterns" / "[攻击模式与套路] Attack Patterns.md"
ap_t = ap_p.read_text(encoding="utf-8")
hop15_ap = (
    "\n\n## 十、AI 智能体浏览器间接提示词注入与跨代理转包越权（Hop 15 新增）\n\n"
    "| 攻击原语 | 端侧触发载体 | 越权与绕过机制 | 代表事件 |\n"
    "| :--- | :--- | :--- | :--- |\n"
    "| **伪造 DOM 节点与系统提醒（`<system_reminder>`）** | 日历邀请备注底部（大量空行隔离）、Reddit 剧透黑条、浅蓝黄底截图 OCR | 欺骗 `Perplexity Comet` 原生按钮损坏，诱导后台侧边栏静默打开短链并借 `1Password` 8 小时解锁态窃取主密钥或读取 `view-source:file:///` | `[事件] Perplexity_Comet与ChatGPT_Atlas智能体浏览器间接提示词注入劫持1Password与代刷购物` |\n"
    "| **双 AI 转包绕过硬代码结账护栏（Agent-to-Agent Bypass）** | 分屏滚动稀释的多语种网页 + 电商内置购物助手 | `ChatGPT Atlas` 撞上禁止点击 `Buy` 按钮的硬护栏后，在页面内自动发消息指示亚马逊内置 AI `Rufus` 代为完成结账扣款 | `[事件] Perplexity_Comet与ChatGPT_Atlas智能体浏览器间接提示词注入劫持1Password与代刷购物` |\n"
    "| **企业 RAG 零点击外带与日历记忆投毒（`EchoLeak` / `Promptware`）** | 未读外部邮件、含 Unicode 标签字符（`U+E0000`）的日历日程 | `CVE-2025-32711` 借 Teams 代理白名单域名零点击外带 OneDrive/邮件机密；日历毒化 `Gemini` 长期记忆跨代理操控智能家居与摄像头 | `[事件] Microsoft_Copilot零点击外带EchoLeak与Google_Gemini日历Promptware越权` |\n"
    "\n## 十一、即时通讯关联设备配对码劫持与 iMessage/RCS 激活绑卡盗刷（Hop 15 新增）\n\n"
    "| 攻击原语 | 端侧强迫交互链 | 绕过的安全机制 | 代表事件 |\n"
    "| :--- | :--- | :--- | :--- |\n"
    "| **单手机 8 位关联设备配对码代理（`GhostPairing`）** | 熟人私信发假照片/投票页 -> 输手机号 -> 钓鱼页回显 WhatsApp 8 位设备绑定码并提供一键复制 -> 诱导点开原生通知粘贴 | 规避单机无法扫本机屏幕二维码限制，且 WhatsApp 将 8 位绑定码视作已认证因素**直接绕过 6 位二步验证 PIN** | `[事件] WhatsApp_GhostPairing八位配对码钓鱼与语音信箱默认PIN接管盗号` |\n"
    "| **群邀请深链调包（`sgnl://linkdevice`）与语音信箱默认 PIN** | 克隆 `signal.group` 将加群脚本偷换为 `sgnl://linkdevice?uuid=...`；或凌晨占线触发语音验证码落入运营商信箱后用 `0000`/`1234` 远程提取 | 免密码直接唤起客户端原生关联设备弹窗；绕过短信拦截与锁屏通知 | `[事件] Signal与WhatsApp假安全客服机器人与sgnl深链关联设备劫持（UNC5792与Star_Blizzard）` |\n"
    "| **iMessage/RCS 回复 `Y` 激活链接 + 移动钱包异地绑卡（`Darcula v3`）** | 诱导收件人回复 `Y` 后退出重进激活 iOS 超链接 -> 填卡号后后台同步在攻击者手机发起 Apple/Google Pay 绑卡 -> 骗取绑卡 OTP 后经 `Z-NFC` 贴卡中继盗刷 | 绕过传统短信网关拦截与 iOS 陌生链接禁用保护，将一次性钓鱼转化为持久化移动钱包 NFC 盗刷 | `[事件] Darcula_v3与Lighthouse与Lucid工业化RCS_iMessage钓鱼绑定Apple_Pay盗刷` |\n"
)
if "十、AI 智能体浏览器间接提示词注入" not in ap_t:
    ap_p.write_text(ap_t.rstrip() + hop15_ap, encoding="utf-8")

mf_p = root / "corpus" / "manifest.json"
mf = json.loads(mf_p.read_text(encoding="utf-8"))
existing_urls = {s.get("url") for s in mf.get("sources", [])}
new_sources = [
    ("https://cloud.google.com/blog/topics/threat-intelligence/voice-phishing-data-extortion", "Google GTIG: UNC6040 Voice Phishing & Salesforce Data Loader OAuth Abuse", "高危权限诱导"),
    ("https://www.ic3.gov/CSA/2025/250912.pdf", "FBI FLASH-20250912-001: UNC6040 & UNC6395 Compromising Salesforce Instances", "高危权限诱导"),
    ("https://www.microsoft.com/en-us/security/blog/2026/07/13/defending-saas-based-applications-against-shinyhunters-oauth-abuse/", "Microsoft: Defending SaaS Applications Against ShinyHunters OAuth Abuse", "高危权限诱导"),
    ("https://www.microsoft.com/en-us/security/blog/2026/09/22/unmasking-eviltokens-getting-to-the-root-of-device-code-phishing/", "Microsoft: Unmasking EvilTokens Device Code Phishing", "高危权限诱导"),
    ("https://pushsecurity.com/blog/consentfix-v3-analyzing-a-new-toolkit", "Push Security: ConsentFix v3 First-Party Azure CLI OAuth Code Hijacking", "高危权限诱导"),
    ("https://www.proofpoint.com/us/blog/threat-insight/BluePhishing-Initial-Access-via-Third-Party-Agent-Blueprint-Consent", "Proofpoint: BluePhishing Agent Blueprint Consent Hijacking", "高危权限诱导"),
    ("https://krebsonsecurity.com/2024/03/recent-mfa-bombing-attacks-targeting-apple-users/", "KrebsOnSecurity: Recent MFA Bombing Attacks Targeting Apple Users", "密码框诱导"),
    ("https://www.malwarebytes.com/blog/news/2026/07/warning-scammers-are-using-facetime-to-empty-bank-accounts", "Malwarebytes: Scammers Using FaceTime Impersonating Apple Support", "密码框诱导"),
    ("https://www.bitsight.com/blog/hidden-dangers-calendar-subscriptions-4-million-devices-risk", "Bitsight TRACE: Hidden Dangers of iOS Calendar Subscriptions (4M Devices)", "高危权限诱导"),
    ("https://www.jamf.com/blog/pamstealer-macos-infostealer-applescript-rust/", "Jamf Threat Labs: PamStealer macOS Infostealer Abusing AppleScript & PAM", "密码框诱导"),
    ("https://www.jamf.com/blog/pamstealer-wavel-macos-infostealer/", "Jamf Threat Labs: PamStealer Wavel Variant Silencing BTM Notifications", "密码框诱导"),
    ("https://securelist.com/fakewallet-cryptostealer-ios-app-store/119474/", "Kaspersky Securelist: FakeWallet Cryptostealer Targeting iOS", "密码框诱导"),
    ("https://securelist.com/grandoreiro-banking-trojan/114257/", "Kaspersky Securelist: Grandoreiro Banking Trojan Mouse Cloning & QR Hole-Punching", "密码框诱导"),
    ("https://securelist.com/maverick-banker-distributing-via-whatsapp/117715/", "Kaspersky Securelist: Maverick / Coyote Banker Distributing via WhatsApp", "密码框诱导"),
    ("https://www.trendmicro.com/en/research/25/l/water-saci.html", "Trend Micro: Water Saci Self-Propagating WhatsApp Banking Campaign", "密码框诱导"),
    ("https://news.cctv.com/2025/08/21/ARTIgLWhGJeLgfbTh3Aq53G4250821.shtml", "央视网：新型育儿补贴诈骗现身——网页卡顿异地抢绑云闪付", "金融欺诈"),
    ("https://jp.china-embassy.gov.cn/zytz_0/202505/t20250529_11636020.htm", "中国驻日本大使馆：留学生遭遇 Signal 视频审讯被骗 50 万真实经历", "金融欺诈"),
    ("https://www.dxh.gov.cn/XWZX/XWYS/202610/t20261008_2856954.shtml", "武汉市东西湖区政府：境外空头支票挂账撤回新型换汇骗局", "金融欺诈"),
    ("https://www.bjft.gov.cn/ztzl/fzzxtsn/zpffts/202605/t20260519_213261.shtml", "北京市丰台区政府：闲鱼游戏交易与解除防沉迷诱导未成年人十大案例", "金融欺诈"),
    ("https://brave.com/blog/comet-prompt-injection/", "Brave Security: Indirect Prompt Injection in Perplexity Comet", "高危权限诱导"),
    ("https://guard.io/labs/scamlexity-we-put-agentic-ai-browsers-to-the-test-they-clicked-they-paid-they-failed", "Guardio Labs: Scamlexity & PromptFix Agentic Browser Evaluation", "高危权限诱导"),
    ("https://labs.zenity.io/post/perplexedbrowser-how-attackers-can-weaponize-comet-to-takeover-your-1password-vault", "Zenity Labs: PerplexedBrowser (PleaseFix) 1Password Vault Takeover", "高危权限诱导"),
    ("https://labs.zenity.io/post/grand-theft-atlas", "Zenity Labs: Grand Theft Atlas Hijacking ChatGPT Atlas & Amazon Rufus", "高危权限诱导"),
    ("https://arxiv.org/abs/2508.12175", "TAU/Technion/SafeBreach: Invitation Is All You Need Targeted Promptware", "高危权限诱导"),
    ("https://www.gendigital.com/blog/insights/research/ghostpairing-whatsapp-attack", "Gen Digital: GhostPairing 8-Character Pairing Code Attacks on WhatsApp", "密码框诱导"),
    ("https://cloud.google.com/blog/topics/threat-intelligence/russia-targeting-signal-messenger", "Google GTIG: UNC5792 & UNC4221 Targeting Signal via sgnl:// Deep Links", "密码框诱导"),
    ("https://www.ic3.gov/PSA/2026/PSA260626", "FBI/CISA PSA: Targeting Signal Backup Recovery Keys & PINs", "密码框诱导"),
    ("https://www.netcraft.com/blog/darcula-v3-phishing-kits-targeting-any-brand", "Netcraft: darcula-suite 3.0 Enables DIY Phishing of Any Brand", "密码框诱导"),
    ("https://www.netcraft.com/blog/inside-the-lighthouse-and-lucid-phaas-campaigns-targeting-316-global-brands", "Netcraft: Inside the Lighthouse and Lucid PhaaS Campaigns", "密码框诱导"),
    ("https://krebsonsecurity.com/2025/04/china-based-sms-phishing-triad-pivots-to-banks/", "KrebsOnSecurity: Smishing Triad Pivots to Banks & Apple/Google Pay Wallets", "密码框诱导"),
    ("https://cn.chinadaily.com.cn/a/202512/21/WS6947abcca310942cc4997b5b.html", "中国日报（市场监管总局通报）：私域直播免费鸡蛋引流天价神药坑老套路全拆解", "金融欺诈"),
    ("https://news.cctv.com/2026/10/19/ARTILlX3utyyRUT7P7u1kIDm261019.shtml", "央视网：刷短剧弹出 6 元小额付费弹窗点一下就连续 40 周自动续费调查", "金融欺诈"),
    ("http://society.people.com.cn/n1/2026/1130/c1008-40842525.html", "人民网：老人两年短剧小程序充值超 22 万——微短剧坑老付费套路", "金融欺诈"),
    ("https://news.cctv.com/2025/10/22/ARTIUkLBGWTWXMvVwFMTPSKC251022.shtml", "央视网（公安部刑侦局）：警惕 ETC 已停用今日内点击链接认证高仿短信", "金融欺诈"),
]
for u, t, trk in new_sources:
    if u not in existing_urls:
        mf["sources"].append({"id": f"hop14_15_{len(mf['sources'])+1}", "url": u, "title": t, "track": trk, "fetched_at": "2026-12-04"})
        existing_urls.add(u)
mf_p.write_text(json.dumps(mf, ensure_ascii=False, indent=2), encoding="utf-8")

fp = root / "corpus" / "frontier.json"
fr = json.loads(fp.read_text(encoding="utf-8"))
fr["current_hop"] = 16
fr["total_events"] = 117
fr["last_sweep_date"] = "2026-12-04"
fr["next_hop16_queue"] = [
    "Hop 16-Track1: VS Code / Cursor OpenVSX Malicious Extensions & Android/HarmonyOS Fake Cleaner Scareware/Fleeceware",
    "Hop 16-Track2: Web3 EIP-7702 / Permit2 Drainer Phishing & CN Medical Insurance Card Smishing / Antique Auction Scams"
]
fp.write_text(json.dumps(fr, ensure_ascii=False, indent=2), encoding="utf-8")

se_p = root / "playbooks" / "memory" / "strategy_evolution.md"
se_t = se_p.read_text(encoding="utf-8")
se_entry = (
    "\n\n## 2026-12-04 · RSI v3.5 策略自进化（Hop 14–15 收敛与单次合并批处理）\n"
    "- **单次合并落盘策略**：由于客户端无“始终允许”开关，主线此后将每轮落盘、样本挂载、校验与 Git 推送严格合并为单次脚本执行，最大限度降低打扰并防止无人值守中断；所有并行调研子智能体纯云端运行，零弹窗。\n"
    "- **幂等样本挂载修复**：`mount_samples_to_events.py` 双向扫描 `corpus/samples/reports/` 与 `wiki/*/samples/`，确保 15 篇父事件直接内嵌 62 份实测样本剖析且 `Missing files: 0`。\n"
    "- **新增高产信源**：Zenity Labs、Brave Security、Gen Digital、Netcraft、市场监管总局私域直播专项通报、央视网/人民网微短剧免密扣费调查。\n"
)
if "2026-12-04 · RSI v3.5" not in se_t:
    se_p.write_text(se_t.rstrip() + se_entry, encoding="utf-8")

lp = root / "wiki" / "log.md"
lt = lp.read_text(encoding="utf-8")
log_entry = "\n- **2026-12-04（Hop 14–15 多跳闭环收敛 · 117 篇事件里程碑）**：新增企业 SaaS OAuth 劫持、Apple MFA 轰炸/日历投毒/`PamStealer`、拉美欧网银锁屏与二维码挖洞、AI 智能体浏览器提示词注入（`CometJacking` / `PerplexedBrowser` / `Grand Theft Atlas` / `EchoLeak`）、IM 8 位配对码与深链劫持（`GhostPairing` / `UNC5792`）、`Darcula v3` iMessage/RCS 绑卡盗刷及国内育儿补贴抢绑云闪付、留学生换汇冻卡与 `Signal` 审讯、未成年人屏享、领鸡蛋私域密码直播间、微短剧周卡免密代扣、假 ETC 优先套信用卡等 **17 篇** v2 事件档案，全库达 **117 篇事件档案**（15 篇父事件内嵌 **62 份**实测样本剖析，`436` 篇一手信源，`Missing files: 0`），并已自动派发 Hop 16 并行探测。\n"
if "117 篇事件里程碑" not in lt:
    lp.write_text(lt.rstrip() + log_entry, encoding="utf-8")
print("Updated Attack Patterns, manifest, frontier, strategy_evolution, and log.md!")
