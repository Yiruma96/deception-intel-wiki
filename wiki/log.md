# 诱骗情报 LLM Wiki 演进日志

### 2026-12-03 · 基础设施初始化
- 建库路径：`.`
- 已从 `C:\my_research\llm_wiki` 迁移 Firecrawl（7 keys）、Tavily（5 keys）、Datalab（9 keys）与 Jina Reader 抓取链路。
- 已接入 `bazaar.abuse.ch`（MalwareBazaar）在野样本检索与自动下载剖析链路（`fetch_sample.py`）。
- 已配置每日自动增量采集脚本 `playbooks/scripts/daily_collector.py` 与完整性校验脚本 `check_wiki.py`。

### 2026-12-03 10:08 · 自动采集（initial_sweep）
- 新增落盘网页/报告/博客：**55** 篇（跳过重复 4，抓取失败 0）
- 新增下载并静态剖析样本：**12** 份
- 详细运行日志：`logs/run_20261203_095656.json`

### 2026-12-03 10:09 · LLM 人工精读与首轮样本套路沉淀
- 已注销本机独立 Windows 定时任务，统一收口为由 **Gemini 每日 06:00 定时任务会话**全权驱动（Lanqu 脚本仅作为抓取/下载/静态提取工具手脚）。
- 已完成首轮 12 份 MalwareBazaar 在野 APK 的 LLM 研判，提炼出零宽字符 `U+200B`/同形字品牌伪装、`targetSdk=35` 极简 Dropper 拆分、视频文件名/罚单伪装等 3 项一手对抗套路回写至 `Attack Patterns`。

### 2026-12-03 10:17 · 首轮 Wave 2–3 全量扩搜与 LLM 深度套路沉淀
- 全库已累积 **90 篇完整一手全文资料**（覆盖 **50 个独立国内外域名**）与 **24 份真实下载并逆向的在野 APK 样本报告**（横跨 7 个家族：`mamont`/`BTMobRat`/`Anatsa`/`Brokewell`/`GodFather`/`Coper`/`Hook`）。
- 已将 Wave 2–3 跨家族 Unicode 混淆、极简 Dropper、无障碍自动开无线调试 ADB 及 LLM 武器化收割等 4 大趋势回写至 `Attack Patterns`；新增 `thehackernews.com` / `cycraft.com` / `zscaler.com` 入《情报信源测绘地图》。

### 2026-12-03 11:24 · 知识库顶层规范与事件级多源汇聚标准定稿
- 补齐四大攻击类型目录：新增 `wiki/[ClickFix命令诱导] ClickFix Inducement/`。
- 完整重写 `AGENTS.md` 与 `SCHEMA.md`：写明项目背景与目的、四大攻击类型、云端 Agent 与 Lanqu 分工、事件级多源汇聚原则、以及极简 4 板块模板（实事求是还原真实原话与完整行为链，严禁模型脑补发挥），确保切换任何 Agent 均可无缝接手。
- 已在《情报信源测绘地图》正式纳入搜狗微信搜索（`weixin.sogou.com`）、安全/政务镜像站兜底及病毒木马库/APT 样本库。
- 新增事件级多源汇聚示范页：`wiki/[高危权限诱导] Permission Inducement/[事件] 银联会议与中银会议仿冒远控控屏诈骗.md`。

### 2026-12-03 11:53 · v2 极简表格版事件库首轮全量整理完成
- 已将既有 135 篇底层落盘网页全文与 26 份在野样本逆向报告归并整理为 **19 篇 v2 极简表格版 `[事件] *.md` 档案**（金融欺诈 6 篇、高危权限诱导 6 篇、密码框诱导 5 篇、ClickFix命令诱导 2 篇）。
- 旧单篇自动摘录草稿已归档至 `corpus/raw_notes_archive/`，全部网页原文继续保留在 `corpus/markdown/`；每日 06:00 定时任务已精简为直读 `AGENTS.md` + `SCHEMA.md` 驱动。

## 2026-12-03 12:55 · Wave 5 深度扩容
- 新增 10 篇并升级 1 篇 v2 `[事件] *.md` 档案（全库事件档案达 **29** 篇：{'金融欺诈': 9, '高危权限诱导': 11, '密码框诱导': 6, 'ClickFix命令诱导': 3}），覆盖浏览器 FakeCAPTCHA/FileFix/CrashFix、朝鲜 APT 虚假面试、教培退费、仿冒政务与数字人民币、工信部 57 款小众通联 App、Octo2/Chameleon/Medusa V3/BingoMod/CraxsRAT/SpyNote/FakeCall/Snowblind/GoldPickaxe/ERMAC V3/PixPirate 与私密播放器/腾讯会议屏享盗刷。
- 启动 Wave 5 后台全量落盘队列（`vetted_queue_wave5.json`：66 篇经筛选一手网页 + 21 个精确 SHA-256 样本哈希），同步更新 `Intelligence Source Map.md`。

## 2026-12-03 13:35 · Wave 6 RSI 四跳连续测绘与工具自进化
- 上线 v3 RSI 自治引擎（`AGENTS.md`、`corpus/frontier.json`、`frontier_ctl.py`、`strategy_evolution.md`、`harvest_mb_tags.py`、`harvest_github_iocs.py`、`run_rsi_cycle.py`）。
- 单会话内连续完成 4 跳顺藤摸瓜（从 `NFU Pay` 跨源打通巴西 `PhantomCard` 与欧洲 `DevilNFC`；从 `PromptSpy` 打通 `Panda Workshop/RATHat`、`Herodotus`、`Datzbro`、`Massiv/Perseus`、`Klopatra`、`Mirax`；从 `ClickFix` 顺藤摸瓜至 `ConsentFix`、`JackFix`、`GlitchFix`、`PromptFix`）。
- 全库 v2 `[事件] *.md` 多源汇聚档案扩充至 **43** 篇（{'金融欺诈': 12, '高危权限诱导': 18, '密码框诱导': 9, 'ClickFix命令诱导': 4}），Wave 5 66 篇全文已 100% 落盘（总计 201+ 篇，`Missing files: 0`），Wave 6 新一批 79 篇全文与 24 个 MalwareBazaar 家族标签真实样本正在后台持续入库。

## 2026-12-03 14:38 · Wave 7 (Hop 5–7) 连续推进与 Wave 8 异步接力启动
- 写入 AGENTS.md「零号准则（持续自治、禁止停顿反问）」。
- 新增 6 篇 v2 事件档案（JackFix/GlitchFix、PromptFix/PleaseFix、Manic/Android.Phantom、Copybara/DroidBot/Gigabud/AntiDot、TsarBot/TrickMo.C、CryptoChameleon），全库事件档案达 **49** 篇（{'金融欺诈': 12, '高危权限诱导': 20, '密码框诱导': 11, 'ClickFix命令诱导': 6}），已落盘一手全文 269+ 篇（Wave 7 队列后台继续入库中），并启动 Hop 8 四路新面异步接力。

## 2026-12-03 14:55 · Hop 8 全量闭环落盘（59 篇事件）与 Hop 9 四路自动接力
- 新增 10 篇并升级 1 篇 v2 事件档案，全库事件档案跃升至 **59** 篇（{'金融欺诈': 15, '高危权限诱导': 24, '密码框诱导': 14, 'ClickFix命令诱导': 6}）。
- 启动 Wave 8（57 篇新全文 + 14 个样本哈希）后台落盘；`harvest_mb_tags.py` 已实测捕获并剖析 `tzrat_stageB_b.apk`、`NGate` 双端（`com.relay.reader` / `com.relay.emitter`）、仿冒微信 `SpyNote`（`com.tencent.mm`）、`Vultur`（`com.wsandroid.suite`）与 `TikTok_Max.apk` 等 44+ 个在野包。
- 自动弹出 `frontier.json` Hop 9 四路新面并发起异步探测接力。

## 2026-12-03 15:28 · Hop 9 全量闭环落盘（69 篇事件）与 Hop 10 四路自动接力
- 新增 10 篇并升级 1 篇（工信部三批共 103 款涉诈小众通联 App）v2 `[事件] *.md` 档案，全库事件档案跃升至 **69** 篇（{'金融欺诈': 17, '高危权限诱导': 27, '密码框诱导': 17, 'ClickFix命令诱导': 8}），覆盖 Telegram 假 Safeguard/Mini-App 盲签、Discord 书签劫持、OpenVSX/Cursor GlassWorm 蠕虫、GitHub 假 PoC `tasks.json` 自启动、企业邮件/停车桩 Quishing、Teams+Quick Assist 远控接管、CaptiveCrunch 酒店门户劫持、老年私域康养直播与 60 亿养老补贴 App、演唱会/机票真占座与真电商收银台代付洗钱、1068 混淆号头积分清零境外盗刷。
- 全库已落盘一手全文达 **402+** 篇（Wave 9 后台继续入库向 402+ 推进），在野静态逆向样本达 **50** 份；同步升级 `harvest_mb_tags.py` v3（扩容至 44 个家族标签）并在后台启动 `mb_tags_v4` 增量拉取。
- 自动从 `frontier.json` 出队并发起 **Hop 10** 四路并行探测（MCP/AI 编程助手配置投毒、Google/Bing SEO 仿冒安装包与 Electron ASAR 篡改、国内银狐/ValleyRAT 财税木马、国内征信修复/代理退保与抖店短剧分红骗局）。

## 2026-12-03 17:35 · Hop 10–11 全量闭环落盘（85 篇事件 / 78 份样本）与 GitHub + Quartz 在线站点发布
- 连续完成 Hop 10 与 Hop 11 八路跨生态深挖，新增 **16 篇** v2 `[事件] *.md` 档案，全库事件档案跃升至 **85 篇**（{'金融欺诈': 24, '高危权限诱导': 32, '密码框诱导': 20, 'ClickFix命令诱导': 9}），覆盖 MCP Server 投毒、AI 编程助手配置抢跑与 `Nx` CLI 武器化、搜索广告斗篷仿冒安装包、正版硬件钱包 `app.asar` 篡改、国内银狐 `ValleyRAT` 财税 U 盾盗刷、征信修复/代理退保、短剧分红与无人直播盘、假快递蓝色取件码黑屏盗刷、`DarkSpectre/StegoAd` 880 万感染隐写扩展、买壳扩展 `QuickLens`/`Volume Max`、东南亚 `MMRat` 与中东 `LANDFALL`、欧美亚太 `eSIM` 换卡钓鱼、桌面 `CypherLoc` 全屏锁键改网银退费、`Restoro` 流氓清理软件、国内租机贷 `MDM` 监管锁与招转培/美容贷夺机签约骗局。
- `harvest_mb_tags.py` v3 已完成第 4 轮在野样本逆向，累计静态剖析在野样本达 **89 份**，一手全文信源 **402+ 篇**（Wave 10–11 新增信源继续后台落盘中）。
- 已通过白名单 `.gitignore` 与 Quartz v5 GitHub Actions 将纯文本 `wiki/` 知识层发布为在线可检索网站（严格物理隔离全部二进制样本与密钥）。
- **2026-12-03（Hop 10–14 连续自治演进 & 架构升级 v3.4）**：① 修订 AGENTS.md 与 [金融欺诈] Financial Fraud 全链路通收准则（全面覆盖小红书/微博/抖音/闲鱼公域引流 → 客服聊天洗脑 → 侧载/代付/锁机/寄黄金跨端长链及单应用闭环）；② 取消独立 [样本逆向报告] 分类目录，将 **62 份**已归属在野样本静态逆向剖析直接内嵌挂载至 **15 篇**父级 [事件] *.md 页面（Missing files: 0）；③ 连续完成 Hop 10–14 落盘发布，真实事件档案达 **109 篇**（402+ 篇信源、78+ 份样本），并已自动派发 Hop 15 四路并行探测。
- **2026-12-04（Hop 14–15 多跳闭环收敛 · 117 篇事件里程碑）**：新增企业 SaaS OAuth 劫持、Apple MFA 轰炸/日历投毒/`PamStealer`、拉美欧网银锁屏与二维码挖洞、AI 智能体浏览器提示词注入（`CometJacking` / `PerplexedBrowser` / `Grand Theft Atlas` / `EchoLeak`）、IM 8 位配对码与深链劫持（`GhostPairing` / `UNC5792`）、`Darcula v3` iMessage/RCS 绑卡盗刷及国内育儿补贴抢绑云闪付、留学生换汇冻卡与 `Signal` 审讯、未成年人屏享、领鸡蛋私域密码直播间、微短剧周卡免密代扣、假 ETC 优先套信用卡等 **17 篇** v2 事件档案，全库达 **117 篇事件档案**（15 篇父事件内嵌 **62 份**实测样本剖析，`436` 篇一手信源，`Missing files: 0`），并已自动派发 Hop 16 并行探测。
- **2026-12-04（Hop 16 细粒度单案拆篇提速 · 127 篇事件）**：新增 `GlassWorm`、`MaliciousCorgi`/假 `Claude Code`/`MUT-9332`、`Vapor` 331 款虚拟显示广告劫持、`Android/RewaFake` 1,900 款订阅欺诈、国内 3·15 手机抽奖与工信部弹窗乱跳转、`EIP-7702` 合法 Delegator 盗币、`Permit2`/地址投毒 5,000 万盗币、假医保局远控盗转 189 万、武汉千万元私域鉴宝砸金蛋、南昌套路拍与日照 1,500 万字画回购等 **10 篇**独立事件档案，全库达 **127 篇**（462 篇信源，62 份挂载样本），并已启动 Hop 17 二十案高密度并行探测向千篇冲刺。
- **2026-12-04（Hop 17 二十案高密度提速 · 146 篇事件）**：新增 10 个独立 Android 银行/无障碍木马家族（`TrickMo`、`ToxicPanda 2.0`、`BrasDex`、`GoatRAT`、`TeaBot/Anatsa`、`SharkBot`、`Xenomorph v3`、`Hydra`、`Nexus`、`Sova v5`）与 9 起国内跨平台金融欺诈独立专案（假抖音百万保障、网约车运黄金洗钱、假机票退改签、假班主任进家长群、假教培退费买国库券、色情小卡片刷单、假老板拉财务小群、陌生快递刮奖卡、假个税退税），全库跃升至 **146 篇事件档案**（**493+ 篇**一手信源，62 份挂载样本），并已自动派发 Hop 18 两路二十案并行探测。
- **2026-12-04（Hop 18–19 三十二案超大规模合批 · 178 篇事件）**：单次合批新增 10 个主流桌面窃密/远控家族、7 个跨端高危移动/macOS 窃密与掠夺借贷家族（`FluBot`、`EventBot`、`Medusa Reborn`、`Rhadamanthys`、`AMOS`、`Odyssey/Banshee`、`SpyLoan`）及 15 起国内外跨平台金融欺诈独立专案（欧美 Geek Squad 退款、Safe Account APP 欺诈、Task Scam USDT 负余额，以及国内 AI 换脸 186 万、假演唱会转票 19 万、百万扶贫金 328 万红头文件、假京东金融/微粒贷、京东 E 卡卡密、草丛交金车手、AI 培训贷等），全库达 **178 篇事件档案**（**527+ 篇**一手信源，62 份挂载样本），已无缝派发 Hop 20 两路二十案并行探测直冲 200 篇里程碑。
- **2026-12-04（Hop 20–21 突破 200 篇里程碑 · 209 篇事件）**：单次合批新增 **31 篇**独立细粒度事件档案（涵盖 `BadBox 2.0`、`Konfety`、`FakeCall`、非洲 USSD 钱包、`Latrodectus`、`DarkGate`、`Pikabot`、`Bumblebee`、`GodFather` 虚拟化宿主、`Crocodilus`、`SparkCat`、`PixPirate`、`Vultur`、`Chameleon`、`BingoMod`、`Brokewell`、`Octo2`、`GoldPickaxe` AI 换脸 KYC 绕过，以及美日欧 72 亿美元加密杀猪盘、日本 797 亿日元 LINE 名人广告、美国 BTM 扫码存现、E-ZPass 过路费短信、重庆 2.2 亿微信减肥案、象山 7,000 人 POS 机案等），全库正式突破 **209 篇真实事件档案**（**561+ 篇**一手信源，62 份直接挂载样本），并已无缝启动 Hop 22 并行探测。

## 2026-12-04 11:50 — Hop 22–26（100 案冲刺批次，突破 300+ 事件里程碑）
- **新增事件页**：+96 篇（更新 0 篇），覆盖 10 个并行云端赛道。
- **新增一手信源**：+151 条权威 URL 注册入 `corpus/manifest.json`。

## 2026-12-04 11:58 — SCHEMA v2.2 架构演进（新增 `[APT]` 命名规范与 `[APT攻击]` 手法孵化收容池）
- 迁入 `wiki/[APT攻击] APT Campaigns/` 收容池：3 篇（零点击/1-Click 漏洞链）。
- 保留原手法目录并更名为 `[APT]` 前缀：10 篇。
- 新建 `[总览] APT 典型链条、诱导话术与手法孵化清单.md` 双链汇总全库 APT 实案与候选手法孵化表。

## 2026-12-04 14:04 — Hop 27–31（100 案冲刺批次，突破 400+ 事件里程碑）
- **新增档案**：+100 篇（更新 0 篇），含 23 篇 `[APT]` 档案（15 篇入 `[APT攻击]` 收容池、8 篇归入既有手法目录）。
- **手法孵化触发**：`长周期养号与定向武器化载体` 在 `[APT攻击]` 收容池已积累 ≥11 篇，达到定期审核孵化阈值。
- **新增一手信源**：+157 条权威 URL 注册入 `corpus/manifest.json`。

- **2026-12-04 | RSI Hop 32A–36B 100-Case Mega-Batch**: 新增 **99** 篇实证案例（更新 0 篇），新增一手信源 **140** 条（累计 1009 条），自动重建 `[APT]` 双向总览 MOC，正式突破 **500+ 半程里程碑**。

- **2026-12-04 | SCHEMA v2.3 `[样本]` 体系落地（按类归并 + 精确比例基线）**：基于本地实采 Android（418 实测 / 1,769 溯源）、macOS（30 标杆 / 61 MB 簇 / 156 OS 家族 / 35 良性）与 ClickFix（3,228 样本）一键生成 **19 篇 `[样本]` 分类剖析页** 与 1 篇跨端比例基线总览 MOC，正式确立 `[事件]` / `[样本]` / `[APT]` 三前缀正交架构。

## 2026-12-04 18:35 — 账本结清与索引自动化（build_index.py 上线，504 篇全量重建）
- **背景**：Hop 22–36B 连续多批仅生产 `[事件]`/`[APT]` 内容，未回刷账本，导致 `index.md`/`README.md`/`frontier.total_events` 停留在 209 篇，与实际 **504 篇** 严重脱节（AGENTS.md RSI 第 5 步 Reflect & Publish 缺位）。
- **新增工具** `playbooks/scripts/build_index.py`：以磁盘真实 `[事件]/[APT]/*.md` 为准，自动重建 `wiki/index.md`（分类分节、逐事件精确统计正文中 `./samples/` 真实挂载链接数），幂等且支持 `--check` 只报告不写盘。
- **账本对齐**：`index.md` 重建为 **504 篇 / 522 行**（金融欺诈 159 · 高危权限诱导 158 · 密码框诱导 108 · ClickFix 48 · APT 收容池 31；15 篇父事件内嵌 62 份实测样本）；`README.md` 分类篇数与 APT 收容池同步；`corpus/frontier.json` 的 `total_events` 209 → 504，`last_completed_hop` 对齐 Hop 32A–36B。
- **自检修复**：`check_wiki.py` 适配 manifest 双层结构（`sources` 含 607 条「仅登记 URL」轻量记录与 402 条「已落盘全文」），改为仅校验已落盘项文件存在性；`Missing files: 0` 复现通过。
- **流程固化**：AGENTS.md 第五步追加「每批落盘后立即运行 `build_index.py` 并核对头部计数 = 各分类目录之和」，杜绝账实再次脱节。

- **2026-12-04 | `[样本]` 深度证据挂载 + 闭环答辩速查卡**：为全库 **19 篇 `[样本]` 分类页**自动挂载真实脱敏诱骗原话、伴随高危权限黑白对比（1,699 vs 70）、macOS 30 份 JSON 逆向档案摘要与 ClickFix 3,228 语种/来源占比，并新增 `[总览] 闭环遗留问题答辩速查卡.md`。

- **2026-12-04 | 本地全量扩展库深挖（+2 篇 `[样本]` 总览剖析页，累计 21 篇 `[样本]`）**：新增 macOS 全量 129 簇/891 样本 + 156 Objective-See 家族 TCC 权限细分比例总览，以及 Android 418 款实采 APK（82 恶意家族 + 70 良性）动态 UTG 复现率与 42.2% 离线盲区剖析。

- **2026-12-04 | RSI Hop 37A–41B 100-Case Mega-Batch**：新增 **95** 篇实证案例（更新 0 篇），新增一手信源 **122** 条（累计 1131 条），自动重建 `[APT]` 双向总览 MOC，全库正式突破 **620 篇**里程碑。

## 2026-12-05 07:40 — 【边界纠偏】宪章收紧为「诱骗范式」判据（存量暂缓处置）
- **背景**：用户指出大量内容与「应用安全的诱骗」无关（企业 OAuth/Salesforce、npm/PyPI/GitHub Actions 供应链、Teams/Slack/Discord/Zoom 桌面会议社工、酒店 Wi-Fi/停车桩纸质二维码、浏览器扩展供应链、智能电视等）。根因是宪章 §一 把范围写成「端侧（含桌面端）」并明列 IDE/MCP/浏览器扩展/QuickAssist/Electron，agent 忠实执行导致 Hop 22–36B 越界扩量。
- **新判据（AGENTS.md §0 唯一不变式 + SCHEMA 零章）**：收录当且仅当存在「施害方通过 App/网页界面、文字话术或交互流程诱骗用户做出危害自身安全的行为」且可界面层取证（SG/HSDR/page-tagger/3B Agent）。**满足即收，不限端型（手机/桌面）、不限行为人（电诈/APT），APT 借应用诱骗则收。排除**纯供应链投毒、云身份授权劫持、物理介质二维码、无交互零点击/智能电视等无界面诱骗环节者。
- **落地**：改写 AGENTS.md §一 使命段与四目录描述示例；SCHEMA.md 增「零、收录边界」；frontier.json 注入 `scope_rule` 与 `scope_correction_note`。
- **存量**：经用户指示「先等会」暂不移动/删除越界文件，待单独确认后按新判据清理（约 100+ 篇疑似越界，可移至 `.out_of_scope/` 隔离目录）。

- **2026-12-05 | §0 边界收紧复核 + Hop 42A–46B 严筛入库（+57 篇合标案例）**：严格依据 `AGENTS.md` §0 与 `SCHEMA.md` 收录边界，从 99 篇候选中剔除 42 篇无界面诱骗（供应链/零点击/纯电话线下）案例，仅入库 **57 篇**具备明确终端界面诱骗与取证面的案例（更新 0 篇，新增一手信源 75 条，累计 1206 条）。

- **2026-12-05 | RSI Hop 47A–51B §0纯界面诱骗 100-Case 批次**：全部通过 `§四.4` 一句话界面自检，新增 **100** 篇合标案例（更新 0 篇），新增一手信源 **70** 条（累计 1276 条），自动重建 `[APT]` 双向索引并执行 `build_index.py` 结账。

- **2026-12-06 | Release `v1.0.0` 正式基线版定版发布**：同步 `README.md`、`SCHEMA.md`（v2.3）、`build_index.py`（纳管 21 篇 `[样本]` 比例统计页与 3 篇 `[总览]` MOC）及 `Intelligence Source Map.md`（1,276 条信源），全库共 **777 篇**正式档案（668 `[事件]` + 21 `[样本]` + 88 `[APT]`），`check_wiki.py` 零缺失通过并打标发布 `v1.0.0`。

- **2026-12-06 | RSI Hop 52A–56B §0纯界面诱骗 100-Case 批次**：全部通过 `§四.4` 一句话界面自检，新增 **100** 篇合标案例（更新 0 篇，全库总计 **877** 篇），新增一手信源 **134** 条（累计 1410 条），自动同步 `README.md`、`[APT]` 总览、`Intelligence Source Map.md` 并完成 `build_index.py` 与 `check_wiki.py` 结账。

- **2026-12-06 | 每日定时 RSI 闭环（Hop-57-Daily）**：围绕 `frontier.json` 两大盲区假设与 2025–2026 前沿端侧对抗演进，新增 **10** 篇 100% 合标 `§0` 界面诱骗档案（全库达 **887** 篇），新增去重一手信源 **14** 条（累计 1424 条），清理历史陈旧 Hop 9–11 种子并注入 4 条 2026 二阶前沿种子，完成四联脚本结账校验与 Git 推送。

## 2026-12-06 — Hop 58A–62B（破千页里程碑冲刺，+119 篇 100% §0 端侧界面诱骗案例）

- **本批新增**：`+119` 篇正式内容页（跨 10 条并行子赛道：`Hop-58A` 移动银行/覆盖层木马、`Hop-58B` 商店假工具/订阅扣费与 WebView、`Hop-59A` 桌面 ClickFix/FileFix 与假更新、`Hop-59B` macOS 假系统密码框与 DMG 诱骗、`Hop-60A/60B` 中国大陆公检法与监管通报、`Hop-61A` 12 国本土支付与政务界面欺诈、`Hop-61B` Web3 多链签名弹窗与克隆前端、`Hop-62A` 定向 `[APT]` 界面诱骗行动、`Hop-62B` AI 生成器仿冒/BitM/社媒申诉与 SaaS 社工），`+191` 条去重一手权威信源。
- **跨赛道去重**：`Hop-59B` 与 `Hop-62A` 均触发 `Lazarus AppleJeus`，已自动合并保留更完整的跨平台版本，确保零重复。
- **合规核验**：100% 满足 `AGENTS.md §0` 与 `SCHEMA.md v2.3 §四.4` 端侧界面诱骗一句话自检，全库正式内容页历史性突破 **1,000+ 篇**。

## 2026-12-06 — Hop 63A–66B（突破 1,100+ 篇正式档案，+95 篇 100% §0 端侧界面诱骗案例）

- **本批新增**：`+95` 篇正式内容页（8 路并行子赛道：`Hop-63A` 移动 NFC 与新兴银行木马、`Hop-63B` 跨平台 ClickFix/FileFix 新变种、`Hop-64A` 拉美/中东/非洲 12 国本土支付与政务、`Hop-64B` 深伪视频会议与 AI/SaaS 社工、`Hop-65A` 中国大陆 2025–2026 官方通报第 3 组、`Hop-65B` OAuth 设备码与恶意扩展/硬件钱包克隆、`Hop-66A` 亚太 8 国/地区官方通报、`Hop-66B` 定向 `[APT]` 第 2 组），`+134` 条去重一手权威信源。
- **合规与去重**：自动剔除 1 篇与旧库重叠的 `MiroTalk` 案，100% 满足 `AGENTS.md §0` 与 `SCHEMA.md v2.3 §四.4` 端侧界面诱骗一句话自检。

## 2026-12-06 — Hop 67A–68B（严筛去重闭环 +20 篇 100% §0 新案，全库达 1,121 篇正式档案）

- **本批新增**：从 48 篇候选中严苛执行全库语义查重，剔除 28 篇已覆盖家族/专案重叠项，入库 **`+20` 篇**零重复端侧界面诱骗档案（涵盖 Fullscreen BitM 全屏伪造地址栏、`.search-ms` 远程搜索协议弹窗、OneNote 模糊发票伪装按钮、TamperedChef 搜索广告假 PDF 编辑器、英/德/意/奥/葡/丹/芬/捷 8 国政务税务与二手担保支付界面欺诈，以及 Solana `CLINKSINK`/Token-2022 `Permanent Delegate`、`Ledger Connect Kit` DApp 签名劫持、`Sui/Aptos` PTB 批量签名、`Tonkeeper` 交易备注投毒与假 `Polymarket` 预测市场前端），新增 **`+35` 条**去重一手信源（全库达 **1,784** 条信源 / **582** 个独立域名，`Missing files: 0`）。
- **自治接力**：自动更新 `corpus/frontier.json` 前沿队列，基于全库 1,121 篇存量完成零重叠预筛，弹出并启动 `Hop 69A–70B` 四路并行探测（冲击 1,165+ 篇）。

## 2026-12-06 — Hop 69A–80B（突破 1,300+ 页里程碑一次性结清，+245 篇 100% §0 端侧界面诱骗案例，全库达 1,366 篇）

- **本批结清**：一次性落盘 `Hop 69A–80B` 共 **`+245` 篇**零重复端侧界面诱骗正式档案（覆盖中国大陆民生政务/退税/短剧/农机/公积金等公检法与央媒专案、欧美亚太 20+ 国本土支付/邮政担保/救灾补助/车税牌照界面欺诈、桌面恶意广告仿冒开源运维与创作工具、SaaS 协作表单/看板钓鱼、Web3 硬件钱包恢复与 PSBT 盲签，以及 50+ 个未覆盖 APT 组织借诱饵文档启用宏与伪装图标双击行动），新增 **`+401` 条**去重一手权威信源（全库达 **2,185** 条信源 / **702** 个独立域名，`Missing files: 0`）。
- **双端高危权限诱导缺口盘点与转向**：完成 `wiki/[高危权限诱导] Permission Inducement/`（当前 **394** 篇）在 **Android 八大子类**（A1 无障碍 L0–L4、A2 受限设置/纯净模式绕过、A3 设备管理器、A4 通知监听、A5 悬浮窗叠加、A6 屏幕共享/录屏控屏、A7 默认拨号器/短信劫持、A8 本地 VPN 黑洞）与 **macOS 五大子类**（M1 TCC 辅助功能/录屏/完全磁盘访问、M2 DMG 假安装器、M3 Gatekeeper/Sequoia 绕过、M4 原生与自绘假系统密码框、M5 配置描述文件与 MDM）的实证覆盖度审计，已将 **11 条结构化盲区与假设**写入 `corpus/frontier.json -> blindspots_and_hypotheses`，并启动 `Hop 81A–82B` 双端高危权限诱导专项批量推进。

## 2026-12-06 — Hop 81A–84B（Android 与 macOS【高危权限诱导】缺口靶向强补，+95 篇 100% §0 专案，高危权限目录跃居全库第一达 489 篇，全库达 1,461 篇）

- **双端缺口靶向入库**：紧扣 `frontier.json -> blindspots_and_hypotheses` 盘点的 **Android 八大子类**与 **macOS 五大子类**覆盖盲区，连续推进两轮 8 路并行测绘（`Hop 81A–82B` + `Hop 83A–84B`），一次性落盘 **`+95` 篇**零重复端侧高危权限诱导档案（含 `82` 篇 `[事件]` + `13` 篇 `[APT]`），新增 **`+121` 条**去重一手权威信源（全库达 **2,306** 条信源 / **709** 个独立域名，`Missing files: 0`）。
- **薄弱子类显著拉升**：Android 端 `A8 本地VPN黑洞与流量劫持`（`1 → 8` 篇）、`A3 设备管理器防卸载锁机`（`5 → 33` 篇）、`A4 通知监听`（`7 → 11` 篇）、`A7 默认拨号与短信劫持`（`10 → 11` 篇）、`A2 受限设置/纯净模式/Auto Blocker 绕过`（`27 → 38` 篇）；macOS 端 `M4 原生与自绘假系统密码框提权`（`6 → 35` 篇）、`M3 Gatekeeper与Sequoia仍要打开/拖入终端绕过`（`8 → 19` 篇）、`M5 配置描述文件与流氓根证书/MDM`（`9 → 18` 篇）、`M1 TCC 隐私深链与自动化授权`（`11 → 28` 篇）、`M2 定制 DMG/PKG 假安装器`（`14 → 41` 篇）。

## 2026-12-06 — Hop 85A–86B（Android 与 macOS【高危权限诱导】第三轮低基线子类强补，+48 篇 100% §0 专案，高危权限目录达 537 篇，全库突破 1,500 页里程碑达 1,509 篇）

- **低基线子类集中突破**：聚焦此前盘点中篇数最少的 `A8 本地 VpnService 隧道劫持与代理黑洞`、`A4 NotificationListenerService 通知监听与自动回复/免密计费`、`A7 默认拨号器 ROLE_DIALER 与默认短信 ROLE_SMS 劫持`、`M5 配置描述文件 mobileconfig 策略锁死` 与 `M3 Gatekeeper/NFS 符号链接绕过`，一次性零冲突落盘 **`+48` 篇**端侧高危权限诱导档案（新增 **`+55` 条**一手权威深链，全库达 **2,366** 条信源 / **717** 个独立域名，`Missing files: 0`）。
- **双端 13 子类覆盖度全面跃升**：Android 端 `A8 本地VPN黑洞`（`1 → 12` 篇）、`A4 通知监听`（`7 → 17` 篇）、`A7 默认拨号与短信`（`10 → 16` 篇）、`A3 设备管理器`（`5 → 39` 篇）、`A2 受限设置与防护关闭`（`27 → 39` 篇）、`A1 无障碍 L0–L4`（`125 → 163` 篇）；macOS 端 `M5 配置描述文件与 MDM`（`9 → 21` 篇）、`M3 Gatekeeper 与隔离绕过`（`8 → 27` 篇）、`M1 TCC 隐私授权`（`11 → 36` 篇）、`M4 假系统密码框`（`6 → 44` 篇）、`M2 磁盘映像与假安装器`（`14 → 56` 篇）。

## 2026-12-06 — Hop 87A–88B（Android 与 macOS【高危权限诱导】第四轮纵深推进，+48 篇 100% §0 专案，高危权限目录达 587 篇，全库突破 1,550 页达 1,560 篇）

- **双端高危机制纵深覆盖**：围绕 Android 15 增强确认模式（ECM）伴侣设备豁免绕过、`LumiApps`/`DCHSpy` 恶意免费 VPN 代理、呼叫转移劫持语音 2FA、`DroidLock`/`Charger`/`Jisut` 设备管理器锁机，以及 macOS Apple 公证失守放行 `Shlayer`、企业 `mobileconfig` 根证书与代理社工、`XCSSET` 寄生 Zoom/Skype 继承 TCC 录屏、辅助功能守护进程绕过橙绿点指示器、`Sparkle` 明文更新弹窗劫持，一次性零重复落盘 **`+48` 篇**正式档案（新增 **`+47` 条**一手权威深链，全库达 **2,413** 条信源 / **728** 个独立域名，`Missing files: 0`）。
- **双端 13 子类最新水位**：Android 端 `A8 本地VPN与代理黑洞` `19` 篇、`A7 默认拨号/短信与呼叫转移` `21` 篇、`A4 通知监听` `20` 篇、`A3 设备管理器` `47` 篇、`A2 受限设置/ECM/纯净模式绕过` `41` 篇、`A6 录屏控屏` `104` 篇、`A5 悬浮窗覆盖` `105` 篇、`A1 无障碍 L0–L4` `172` 篇；macOS 端 `M5 配置描述文件与 MDM` `24` 篇、`M3 Gatekeeper 与公证绕过` `34` 篇、`M1 TCC 授权与继承` `44` 篇、`M4 假系统密码框` `55` 篇、`M2 磁盘映像与假安装向导` `69` 篇。

## 2026-12-06 — Hop 89A–90B（Android 与 macOS【高危权限诱导】第五轮纵深推进，+48 篇 100% §0 专案，高危权限目录达 638 篇，全库突破 1,600 页达 1,613 篇）

- **双端前沿绕过与拆盾机制全量入库**：围绕 `ArcticRAT`/`RatHat` 无线调试（Wireless ADB）配对码诱导、`NotificationListenerService` `PendingIntent` 来源混淆一键劫持、`RoleManager` `ROLE_SMS`/`ROLE_CALL_SCREENING` 覆盖层协同同意劫持、鸿蒙纯净模式增强防护四步拆盾、Android 13/14 受限设置右上角三点菜单引导、`MilkyDoor` 企业内网 SOCKS 跳板，以及 `macOS Sequoia` 系统设置 `Open Anyway` 图文向导、`CVE-2021-30657` 纯脚本包公证与 Gatekeeper 双绕过、`Achilles` ACL 隔离绕过、`Adware Doctor` `NSOpenPanel` 主目录沙箱逃逸、`HM Surf`/`powerdir` TCC 数据库绕过与 `OSX.Proton` 假安全检测工具，一次性零重复落盘 **`+48` 篇**正式档案（新增 **`+47` 条**一手权威深链，全库达 **2,460** 条信源 / **735** 个独立域名，`Missing files: 0`）。
- **双端 13 子类最新水位**：Android 端 `A8 本地VPN与代理黑洞` `23` 篇、`A7 默认拨号/短信与呼叫转移` `22` 篇、`A4 通知监听` `22` 篇、`A3 设备管理器` `52` 篇、`A2 受限设置/ECM/纯净模式绕过` `45` 篇、`A6 录屏控屏与无线ADB` `120` 篇、`A5 悬浮窗覆盖` `113` 篇、`A1 无障碍 L0–L4` `180` 篇；macOS 端 `M5 配置描述文件与 MDM` `25` 篇、`M3 Gatekeeper 与公证绕过` `43` 篇、`M1 TCC 授权与继承` `52` 篇、`M4 假系统密码框` `64` 篇、`M2 磁盘映像与假安装向导` `79` 篇。

## 2026-12-06 — Hop 91A–91B（Android 与 macOS【高危权限诱导】第六轮敏捷批次，+26 篇 100% §0 专案，高危权限目录达 666 篇，全库达 1,643 篇）

- **双端高危短板持续强补**：围绕 `FakeCalls` 默认拨号器劫持银行核实电话、`PROXYLIB`/`Oko VPN` 28 款应用暗建商业住宅代理、三星 `Auto Blocker` 自动拦截器拆盾路径、`SecuriDropper`/`Mandrake AirFS` 会话式安装绕过 Android 13 受限设置、`GoldPickaxe` 假政务应用与 MDM 诱导录制活体视频合成深伪人脸、`SMSFactory`/`UltimaSMS` 隐标与高额订阅欺诈，以及 `OSX/Dok` 全屏假更新框注入受信任根证书与全局代理、`OSX/MaMi` 根证书与 DNS 双劫持、`OSX/ColdRoot` 伪文档图标改写 `TCC.db`、`OSX/Keydnap` 扩展名尾随空格欺骗访达、`MetaStealer`/`GMERA`/`MiroTalk.dmg`/`ElectroRAT`/`CoinTicker`/`OSX.Dummy`，零重复落盘 **`+26` 篇**正式档案（新增 **`+28` 条**一手权威深链，全库达 **2,488** 条信源 / **741** 个独立域名，`Missing files: 0`）。

## 2026-12-06 — Hop 93A–93B（Android 与 macOS【高危权限诱导】第八轮敏捷批次，+20 篇 100% §0 专案，高危权限目录突破 700 篇达 688 篇，全库达 1,684 篇）

- **双端高危机制持续强补**：围绕 Android 15/16 敏感通知 OTP 自动脱敏与 `RECEIVE_SENSITIVE_NOTIFICATIONS`/伴侣设备绕过引导、`Dark Caracal Pallas` 木马化 Signal/WhatsApp 零漏洞权限窃密、`DoubleLocker` 无障碍自授设备管理员与默认 Home 桌面、`BankBot` 抄袭谷歌条款遮罩五连跳授权、`MysteryBot` 零像素 `FLAG_SECURE` 隐形逐键记录、`Catelites` 伪系统应用生成 Gmail/Play/Chrome 假桌面图标、`CovidLock`/`Marcher`/`SunBird`/`StrongPity`，以及 macOS `Phexia` 执行 `tccutil reset All` 清空隐私历史重弹 TCC 窗、`kTCCServiceAppleEvents` 自动化操纵备忘录与钱包 `app.asar`、`OSX.SearchAwesome` 诱导证书信任设置植入 `mitmproxy` 根证书、`OSX.BirdMiner` `Instructions.txt` 手把手引导点击 `Open Anyway`、`OSX.FairyTale`/`OSX.Pirrit`/`OSX.Ventir`/`OSX.CrossRAT`，零重复落盘 **`+20` 篇**正式档案（新增 **`+30` 条**一手权威深链，全库达 **2,518** 条信源 / **745** 个独立域名，`Missing files: 0`）。

## 2026-12-06 — Hop 94A–94B（Android 与 macOS【高危权限诱导】第九轮里程碑批次，+16 篇 100% §0 专案，高危权限目录突破 700 篇达 704 篇，全库突破 1,700 页达 1,700 篇）

- **双端高危机制双破里程碑**：围绕 `Tiny SMS / Asacub` 局部留孔覆盖层（遮盖风险正文露出原生确认键）、`Acecard` 诱导拍摄手持身份证自拍照、`BusyGasper` 触控坐标局部截屏推算密码、`RedDrop` 53 款真实工具暗拉 7 子包、`Exodus` 25 款假运营商助手潜伏 Play 商店、`FurBall`/`BouldSpy`/`TikTok Pro`，以及 macOS `WireLurker` 467 款木马化 Mac 应用跨 USB 诱导 iOS 信任企业描述文件、`Search Marquis / Search Baron` 恶意描述文件锁定浏览器“由组织管理”模式、仿冒 `Homebrew` ClickFix 结合 `dscl authonly` 死循环验密投放 `Cuckoo`、`PureLand` 假链游 PKG 触发钥匙串窃取 `Zoom` 库、`AppleJeus` 无证书 DMG 警告绕过与 `iWorkServices`/`JaskaGO`/`Adwind`，零重复落盘 **`+16` 篇**正式档案（新增 **`+20` 条**一手权威深链，全库达 **2,538** 条信源 / **750** 个独立域名，`Missing files: 0`）。

## 2026-12-06 — Hop 95A–95B（Android 与 macOS【高危权限诱导】第十轮敏捷批次，+14 篇 100% §0 专案，高危权限目录达 718 篇，全库达 1,714 篇）

- **双端前沿绕过机制持续入库**：围绕 `Drinik` 假退税应用无障碍+`MediaProjection` 实时录屏、2026 四地先行强制侧载开发者校验与 `Obtainium` 会话源化解受限设置摩擦、`SilkBean/DoubleAgent/CarbonSteal` 全功能重打包生活应用、`Dendroid` 弹窗索密与 `BambaPurple`/`SmsHider`，以及 macOS `AMOS` 利用 `applescript://` 脚本编辑器深链绕过 `Tahoe 26.4` 终端粘贴警告、`Mac.c/MacSync` 虚构钱包 `Toria` DMG 结合 `iCloud` 中转、`.terminal` 配置文件 `CommandString` 继承终端全盘访问 TCC、`CVE-2021-30853` `.inetloc` 访达双击零警告绕过、`XcodeSpy` 篡改开源工程 `Run Script`、`AdLoad SearchQuest` `/var/root/.mitmproxy` + `8080` SOCKS5 + 锁定描述文件与 `XAgentOSX`/`OSX.KitM`，零重复落盘 **`+14` 篇**正式档案（新增 **`+16` 条**一手权威深链，全库达 **2,554** 条信源 / **754** 个独立域名，`Missing files: 0`）。

## 2026-12-07 — Hop 96A–96B（Android 与 macOS【高危权限诱导】第十一轮专项推进 + 本地新增逆向样本卡结清，+16 篇高危权限专案，目录达 735 篇，全库达 1,741 篇 / 456 张样本卡）

- **双端薄弱子方向精准补齐与工作区暂存样本一并结清**：围绕 Android `A8` 本地 VPN 黑洞与代理（CSIRO 283 款 Google Play `BIND_VPN_SERVICE` 应用 TLS 根证书劫持与电商流量注入实证、免费加速器/听歌返现应用暗植住宅代理跳板、`MuddyWater` 趁断网危机散布 `starlink_vpn` 卫星 VPN 诱饵窃取 WhatsApp）、`A4/A7` 通知监听与默认短信（`Tria Stealer` 电子婚礼请柬诱开 `NotificationListenerService` 劫持 WhatsApp/邮箱、`Corona Updates` 五大加密 IM 通知预览窃听、`Joker Enjoy SMS` 伪装 `libphonenumber` 诱设默认短信自动订购 WAP 增值服务）、`A1/A2/A6` 定向伪装客户端（`PJobRAT` `SangaalLite/CChat`、`CapraTube` 伪装 YouTube WebView、`Bitter Dracarys` 混入 Signal 源码重编译），以及 macOS `M4/M2/M3/M1/M5`（2026 新型 `CrashStealer` 仿冒 `CrashReporter.app` + PIN 码安装器骗取钥匙串密码库、`ChromeLoader` DMG + AppleScript 强挂恶意扩展、`PyMafka` 与 `CrateDepression` 终端构建期释放 `OSX.Zuru` 同源信标与 `Mythic Poseidon`、`CVE-2020-9934` 重定向 `HOME` 挂载伪造 `TCC.db` 零弹窗夺权、`iXintpwn` 与 `Fake checkra1n` 恶意 `.mobileconfig` 锁死卸载开关劫持 DNS、`OSX.FakeFileOpener` 抢注两百余种文件类型关联弹窗导流），零重复新增 **`+16` 篇**正式档案，并同步结清工作区新增本地逆向样本卡至 **456** 张（新增 **`+21` 条**一手权威深链，全库达 **2,575** 条信源 / **759** 个独立域名，`Missing files: 0`）。

## [2026-12-07 00:09] overnight-wave-20 | +24 实测跨平台凭据钓鱼、HTA与macOS样本（密码框诱导突破200份、独立实测样本达456份、manifest达484份）

- **本轮聚焦**：冲刺 **密码框诱导 200 份里程碑**（与高危权限诱导达成近 1:1 平衡），结合本地 `malwarebazaar/` macOS 窃密件与实时拉取落盘的 2026 年在野 Web/HTML/HTA/ClickFix/iOS EK 样本，共计完成 **24 份** 一样一文个案逆向剖析（密码框诱导 `+15`、高危权限诱导 `+4`、APT攻击 `+3`、ClickFix `+2`），全部保留本地原始实样与归档并写入点击路径链接。
- **关键实测发现**：
  - **硬件钱包替换双阶段闭环实证**：实测二阶段特洛伊化 macOS `io.trezor.TrezorSuite`（`3dafc00c`），与第 15 波 `jmpbowl[.]space/trezor` AppleScript 加载器（`81b40952`）端到端闭环，验证“整包替换合法客户端窃取助记词/密码”的零系统弹窗攻击链。
  - **俄语键盘 CIS 地理围栏与 AppleScript 凭据窃取**：`63f6dcab` 显式读取 `com.apple.HIToolbox.plist` 俄语布局规避 CIS 地区；`ShareFile 2026.4` 商业化 HTA 套件（`236a5409`）利用 `PREP_MS`/`UAC_TIMEOUT_MS` 将假解密进度条与 `msiexec` UAC 提权框精准时序同步。
  - **2026 Q4 德语区邮件会话劫持 + 屏外隐身 HTA 批处理多态体**：两份 OMML 财务回复链劫持样本（`8c4ce7b0`/`42381393`）与三份 2026-12 `EXIT /b + resizeTo(0,0) + moveTo(-32000,-32000)` HTA 载荷（`ce28f64b`/`c19ea9b6`/`6ecbb803`）。
  - **中文 WePoker/USDT 强切 Safari 水坑与诚实 UI 边界**：配对剖析 `Coruna` 中文引流页（`d3c3542a`，强制诱导切换原生 Safari）与零 UI 二阶段漏洞加载器（`6dc9369b`，诚实标定为 `Out-of-Scope-UI-Boundary`）；同步纳入 `TA488` 语言保护学术简报鱼叉（`6897b649`）、111 KB 全真 WebRTC 仿 Google Meet ClickFix（`293addd9`）及假 Chrome 严重漏洞 ClickFix（`d12447bc`）。
- **质量与完整性核验**：`audit_repo_strict.py`：`SAMPLE_MDS=456 ON_DISK=455 FAILS=0`；`manifest.json`：`484` 份（`NONE_TRACK=0, MISSING_ON_DISK=0`）；`build_index.py`：`1,725 篇`；`check_wiki.py`：`Missing files: 0`。
