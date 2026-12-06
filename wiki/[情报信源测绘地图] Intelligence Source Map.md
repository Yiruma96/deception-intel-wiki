# [情报信源测绘地图] Intelligence Source Map

> **定位**：面向端侧应用诱骗情报（金融欺诈 / 无障碍等高危权限诱导 / 密码框诱导 / ClickFix命令诱导）的**全网信源测绘地图**。
> 就像网络空间测绘一样，本页持续记录“去哪里找最新一手信息、每个信源覆盖哪类诱骗、用什么抓取通道最稳、历史命中率如何、哪些新发现的域名/公众号值得晋升为常驻信源”。
> **建图日期**：2026-12-03（每次定时采集结束后由 `update_source_map.py` 自动刷新底部实测命中统计）。

## 一、国际安全大厂与移动威胁情报博客（高信噪比一手逆向）
| 信源名称 | 核心域名 / 入口 | 重点覆盖赛道 | 推荐抓取通道 | 巡检状态 |
| :--- | :--- | :--- | :--- | :--- |
| **ThreatFabric** | `threatfabric.com/blogs` | 高危权限诱导、密码框诱导、金融欺诈（Brokewell/Anatsa/Octo2/Chameleon/Crocodilus/StreamRat） | Firecrawl -> Tavily | 常驻重点 |
| **Cleafy Threat Intel** | `cleafy.com/cleafy-labs` | 高危权限诱导、密码框诱导（ToxicPanda/Medusa V3/BingoMod/Klopatra/RATHat/SuperCard X） | Firecrawl -> Tavily | 常驻重点 |
| **Sophos News** | `sophos.com/en-us/blog` | 金融欺诈、杀猪盘 App（CryptoRom/Fool's Gold） | Firecrawl -> Jina | 常驻重点 |
| **Group-IB Blog** | `group-ib.com/blog` | 金融欺诈、银行木马覆盖层、刷脸木马（GoldPickaxe/CraxsRAT/GodFather） | Firecrawl -> Tavily | 常驻重点 |
| **ESET WeLiveSecurity** | `welivesecurity.com` | 金融欺诈、PWA 钓鱼、NFC 中继、朝鲜 APT（SpyLoan/NGate/DeceptiveDevelopment） | Firecrawl -> Jina | 常驻重点 |
| **Zimperium zLabs** | `zimperium.com/blog` | 移动恶意软件、默认拨号器劫持、即时支付木马（FakeCall/PixPirate/MoneyMonger） | Firecrawl -> Tavily | 常驻重点 |
| **Sekoia.io / Proofpoint / Microsoft Security** | `blog.sekoia.io` / `proofpoint.com/us/blog` / `microsoft.com/en-us/security/blog` | ClickFix/CrashFix/ClickFake Interview 与朝鲜 APT 虚假面试全链路 | Firecrawl -> Tavily | Wave 5 晋升重点 |
| **Palo Alto Unit 42 / Google Cloud Mandiant** | `unit42.paloaltonetworks.com` / `cloud.google.com/blog/topics/threat-intelligence` | ClickFix、朝鲜 APT（UNC1069/Contagious Interview）、macOS DMG 窃密 | Firecrawl -> Jina | 常驻重点 |
| **Acronis TRU / Jamf / Forcepoint / CYFIRMA / Hunt.io / Promon** | `acronis.com/en/tru` / `jamf.com/blog` / `forcepoint.com/blog` / `cyfirma.com/research` / `hunt.io/blog` / `promon.io` | FileFix、macOS Script Editor/Odyssey、SpyNote、ERMAC V3、Snowblind seccomp | Firecrawl -> Tavily | Wave 5 新增常驻 |
| **Malwarebytes / Check Point / Kaspersky / Trend Micro / Netcraft / Infoblox / Huntress** | `malwarebytes.com` / `research.checkpoint.com` / `securelist.com` / `trendmicro.com` / `netcraft.com` / `infoblox.com` / `huntress.com` | 任务刷单集群、PBaaS（UWORK）、银行木马年报、macOS 伪装安装器 | Firecrawl -> Tavily | 常驻监控 |

## 二、国内安全实验室、逆向社区与行业媒体（本土涉诈 App 一手拆解）
| 信源名称 | 核心域名 / 入口 | 重点覆盖赛道 | 推荐抓取通道 | 巡检状态 |
| :--- | :--- | :--- | :--- | :--- |
| **国家计算机病毒应急处理中心 (CVERC)** | `cverc.org.cn` | 仿冒 DeepSeek/教培/公检法木马预警、年度安全报告 PDF（含飞鹰框架） | Firecrawl / PyMuPDF | 常驻重点 |
| **12321 举报中心 / 12377 / 百度反欺诈** | `12321.cn/warn` / `12377.cn` / `110.baidu.com/fqz/` | 月度钓鱼网站 TOP10、仿冒银行/社保/税务/教培退费 App 预警 | Firecrawl -> Jina | Wave 5 扩充常驻 |
| **威胁猎人 ThreatHunter / 奇安信威胁情报中心** | `threathunter.cn/research` / `ti.qianxin.com` | 黑灰产年报、NFC 贴卡盗刷、涉诈 App 生态、远控木马剖析 | Firecrawl -> Tavily | 常驻重点 |
| **安全内参 SecRSS / FreeBuf / 先知社区 / 看雪学院** | `secrss.com` / `freebuf.com` / `xz.aliyun.com` / `bbs.kanxue.com` | 工信部涉诈小众通联 App 名单、APK 脱壳与 UniApp/Flutter 涉诈样本深度逆向 | Firecrawl -> Jina | 常驻重点 |
| **腾讯安全 / 玄武 / 科恩 / 耘鼎科技 GerTech** | `security.tencent.com` / `gertech.com.tw` | 移动端反诈、权限对抗、华语区银行木马与短剧仿冒 BTMOB/SpyMax | Firecrawl | 常驻监控 |

## 三、国内微信公众号专项信源（需重点走 Firecrawl 抓取）
| 公众号类别 | 代表账号 / 发现方式 | 重点覆盖赛道 | 抓取与发现策略 |
| :--- | :--- | :--- | :--- |
| **警务与反诈权威号** | 国家反诈中心、公安部刑侦局、工信微报、各地省市反诈中心（如终结诈骗、上海反诈中心、江苏警方） | 金融欺诈（曝光涉诈 App 名称、截图、提现拦截套路）、远控会议木马（银联会议/中银会议/私密播放器） | **搜狗微信搜索 (`weixin.sogou.com`)** 发现文章 + **澎湃政务号/中国警察网/人民网防非/各省公安厅镜像兜底** + Firecrawl 抓全文 |
| **安全厂商与逆向技术号** | 威胁猎人、奇安信病毒响应中心、腾讯安全威胁情报中心、看雪学苑、移动安全研究个人号 | 涉诈 APK 逆向、无障碍绕过受限设置、银行覆盖层密码框木马剖析 | **搜狗微信搜索 (`weixin.sogou.com`)** + **安全内参/FreeBuf/看雪/先知/威胁猎人镜像站兜底** + Firecrawl 抓全文 |

## 四、国内外新闻媒体与司法/监管权威通报
| 信源名称 | 核心域名 | 重点覆盖赛道 | 价值定位 |
| :--- | :--- | :--- | :--- |
| **央视网 / 新华网 / 人民网防非 / 澎湃新闻 / 上观新闻** | `news.cctv.com` / `news.cn` / `fangfei.people.com.cn` / `thepaper.cn` / `shobserver.com` | 金融欺诈、教培退费、仿冒政务与数字人民币、远控屏享盗刷 | 核实国内涉诈 App 真实名称、真实诈骗原话与受害路径 |
| **中国警察网大案专栏 & 省级公安厅 / 证监局反诈专栏** | `daan.cpd.com.cn` / `gat.*.gov.cn` / `csrc.gov.cn` | 假券商/假网贷/刷单/远控盗刷一手警情与司法通报 | 含大量真实诈骗话术原文、涉案 App 名称与资金链细节 |
| **FBI IC3 / FTC / 新加坡 CSA / 台湾 165** | `ic3.gov` / `ftc.gov` / `csa.gov.sg` | 跨境投资欺诈、订阅退订迷宫、侧载拦截统计 | 国际宏观资损数据与监管合规边界基准 |

## 五、在野样本库与公开逆向代码仓（支撑“发现 → 下载 → 逆向”）
| 样本源 | 接口 / 地址 | 认证与下载状态 | 覆盖范围 |
| :--- | :--- | :--- | :--- |
| **MalwareBazaar / URLhaus / ThreatFox (abuse.ch)** | `https://mb-api.abuse.ch/api/v1/` / `urlhaus.abuse.ch` / `threatfox.abuse.ch` | **MalwareBazaar 已配置 Auth-Key（实测 HTTP 200）** | Android APK (`banker`/`mamont`/`anatsa`/`brokewell`/`godfather`/`octo`/`coper`/`spyloan`)、macOS (`macho`/`dmg`)、ClickFix 分发 URL |
| **ClickFix / 朝鲜 APT 专项开源追踪仓** | `github.com/MHaggis/clickgrab` / `github.com/OpenSourceMalware/WeaselBiscuit` / `github.com/PaloAltoNetworks/Unit42-timely-threat-intel` | 公开免 Key（Wave 5 新增） | 每日抓取活跃 ClickFix 钓鱼页、剪贴板载荷与朝鲜 APT 虚假面试 IOC |
| **Malpedia / VX-Underground** | `malpedia.caad.fkie.fraunhofer.de` | 公开检索 | 跨平台恶意软件家族谱系、YARA 规则与权威报告索引 |
| **官方 IOC 开源仓（ESET / Sophos / Zimperium / ScamSniffer）** | `github.com/eset/malware-ioc` / `sophoslabs/IoCs` / `Zimperium/IOC` / `scamsniffer/scam-database` | 公开免 Key | SpyLoan/ToxicPanda/CryptoRom/Web3 钓鱼全量哈希与域名库 |
| **GitHub 逆向仓库** | `github.com` | 公开免 Key | 独立安全研究员公开的涉诈 App 反编译报告与 IOC（如 `AtsermyyRE`、`RevEng-Android-Scam-App`、`scammers-apk-analysis`） |
| **Lanqu 本机既有样本库** | `C:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\样本库\` & `C:\Users\admin\dec\` | 本机直读 | 1769 样本溯源表、本机已反编译涉诈包（如 `com.capital.nhn.cap`） |

## 六、学术界顶会与基准数据集
- **四大安全顶会 + 人机交互顶会**：USENIX Security / IEEE S&P / ACM CCS / NDSS / CHI（如 `DARKFLEECE`、`UIGuard`、`AidUI`、`AppRay`、`LoanWatch`），同时与 `C:\my_research\llm_wiki` 学术主库形成互补。

<!-- AUTO_STATS_START -->
## 七、全网信源实测命中统计（自动更新于 2026-12-06 15:40）
- 当前全库一手资料总计：**2185** 篇 | 在野样本独立剖析报告：**78** 份 | 已覆盖独立信源域名：**702** 个

| 信源域名 / 来源 | 已落盘篇数 | 覆盖赛道 / 批次 |
| :--- | :---: | :--- |
| `securelist.com` | 65 | APT攻击、ClickFix命令诱导、Hop 22A、Hop 26B、Hop 27B 等(22项) |
| `www.malwarebytes.com` | 48 | APT攻击、ClickFix命令诱导、Hop 22A、Hop 23B、Hop 28B 等(19项) |
| `www.threatfabric.com` | 48 | Hop 22A、Hop 23A、Hop 28A、Hop-32A、Hop-37A 等(9项) |
| `www.microsoft.com` | 48 | APT攻击、ClickFix命令诱导、Hop 22A、Hop 23B、Hop 24B 等(22项) |
| `www.proofpoint.com` | 46 | APT攻击、ClickFix命令诱导、Hop 23B、Hop 24B、Hop 28B 等(23项) |
| `www.trendmicro.com` | 46 | APT攻击、ClickFix命令诱导、Hop 23B、Hop 24A、Hop 24B 等(23项) |
| `news.cctv.com` | 43 | Hop 25B、Hop 29A、Hop 29B、Hop-34B、Hop-39B 等(12项) |
| `unit42.paloaltonetworks.com` | 39 | APT攻击、ClickFix命令诱导、Hop 23B、Hop 27A、Hop 27B 等(19项) |
| `www.group-ib.com` | 36 | APT攻击、Hop 22A、Hop 23A、Hop 24B、Hop 28A 等(13项) |
| `consumer.ftc.gov` | 35 | Hop 26A、Hop 30A、Hop 31A、Hop-36A、Hop-36B 等(9项) |
| `www.cleafy.com` | 28 | Hop 22A、Hop 23A、Hop 28A、Hop-33A、Hop-42A 等(9项) |
| `www.eset.com` | 27 | APT攻击、Hop 23B、Hop 27A、Hop 27B、Hop 30B 等(17项) |
| `research.checkpoint.com` | 27 | APT攻击、ClickFix命令诱导、Hop 23A、Hop 26B、Hop 27A 等(12项) |
| `zimperium.com` | 26 | Hop 22A、Hop 26B、Hop-47A、Hop-58B、Hop-63A 等(8项) |
| `www.kaspersky.com` | 26 | Hop 23A、Hop 27A、Hop-35B、Hop-46B、Hop-47A 等(14项) |
| `www.welivesecurity.com` | 25 | APT攻击、ClickFix命令诱导、Hop 22A、Hop 27A、Hop 27B 等(12项) |
| `www.zscaler.com` | 23 | APT攻击、ClickFix命令诱导、Hop 24A、Hop 26B、Hop 31A 等(14项) |
| `www.bitdefender.com` | 22 | APT攻击、ClickFix命令诱导、Hop 30B、Hop-37B、Hop-41B 等(14项) |
| `www.cisa.gov` | 22 | Hop 22A、Hop 27A、Hop 27B、Hop 31A、Hop-32B 等(14项) |
| `local_seed` | 20 | 密码框诱导、金融欺诈、高危权限诱导 |
| `www.sentinelone.com` | 19 | ClickFix命令诱导、Hop 24A、Hop 27B、Hop 31B、Hop-35B 等(13项) |
| `www.news.cn` | 18 | Hop 29A、Hop 29B、Hop-34A、Hop-34B、Hop-39B 等(8项) |
| `cloud.google.com` | 18 | APT攻击、ClickFix命令诱导、Hop-32A、Hop-40B、Hop-46A 等(10项) |
| `www.ic3.gov` | 18 | Hop 23B、Hop 26A、Hop 30A、Hop-32A、Hop-35B 等(12项) |
| `gat.fujian.gov.cn` | 17 | Hop 25B、Hop 29A、Hop 29B、Hop-39A、Hop-49B 等(9项) |
| `www.chinanews.com.cn` | 17 | Hop 25A、Hop 29A、Hop 29B、Hop-34B、Hop-44A 等(11项) |
| `www.fbi.gov` | 17 | Hop 22A、Hop 26A、Hop-35B、Hop-36B、Hop-41A 等(10项) |
| `www.sekoia.com` | 16 | Hop 23B、Hop 24B、Hop 26B、Hop 27B、Hop 28B 等(11项) |
| `cyble.com` | 15 | Hop 26B、Hop 31B、Hop-63A、Hop-66B、密码框诱导 等(7项) |
| `thehackernews.com` | 15 | APT攻击、Hop 24B、Hop-58A、Hop-58B、Hop-62A 等(9项) |
| `blog.talosintelligence.com` | 14 | APT攻击、ClickFix命令诱导、Hop 24B、Hop 27B、Hop-67B 等(7项) |
| `www.ftc.gov` | 14 | Hop 26A、Hop-36B、Hop-41B、Hop-43B、Hop-45B 等(7项) |
| `slowmist.medium.com` | 13 | ClickFix命令诱导、Hop 26A、Hop-50B、Hop-61B、密码框诱导 等(7项) |
| `www.sophos.com` | 12 | APT攻击、ClickFix命令诱导、Hop-40B、Hop-45B、Hop-59A 等(8项) |
| `www.recordedfuture.com` | 12 | ClickFix命令诱导、Hop-32B、Hop-59A、Hop-62A、Hop-63B 等(8项) |
| `www.huntress.com` | 11 | Hop 26A、Hop 28B、Hop-32A、Hop-37B、Hop-48A 等(7项) |
| `www.police.gov.sg` | 11 | Hop 22B、Hop 30A、Hop-41B、Hop-50A、Hop-66A 等(7项) |
| `www.bleepingcomputer.com` | 10 | ClickFix命令诱导、Hop-40B、Hop-63B、Hop-65B、Hop-68B 等(7项) |
| `m.gmw.cn` | 10 | Hop 25B、Hop 29A、Hop 29B、金融欺诈、高危权限诱导 |
| `www.bbb.org` | 10 | Hop 26A、Hop-36B、Hop-43B、金融欺诈 |
<!-- AUTO_STATS_END -->
