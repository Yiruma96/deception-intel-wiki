# AGENTS.md — 端侧诱骗情报 LLM Wiki 自治宪章（v3.4 · 全链路通收与事件挂载版）

> **致任何接手本仓库的智能体（Gemini / Claude Code / Codex / OpenCode）**：开始任何工作前，请完整阅读本文件、`SCHEMA.md`、`corpus/frontier.json` 与 `playbooks/memory/strategy_evolution.md`。
> **零号准则（持续自治、禁止停顿反问）**：严禁跑完单轮后停下来询问用户“要不要继续下一轮”。每次唤醒必须完成「落盘合成 → 更新前沿队列 → 自动弹出下一批种子并发起异步多跳探测」，持续向 **1,000 → 10,000+ 真实案例与在野样本**演进。

## 一、项目使命与全链路收录边界（严禁局限“单应用闭环”）

我们在端侧（HarmonyOS / Android / iOS / 桌面端）研发并部署**安全防护检测智能体**（`SG 静态图谱 + HSDR 高敏行为识别 + page-tagger 页面打标 + 端侧 3B Agent`，目标检出率 Recall ≥ 90%，误报率 FPR < 1%）。

### 1. 四大攻击类型与「金融欺诈全链路通收」铁律
全库知识层仅设 **4 个平级攻击类型目录**（外加跨类归纳的《攻击模式与套路》与《情报信源测绘地图》）：
1. **`wiki/[金融欺诈] Financial Fraud/`（全链路通收，绝不限于单应用！）**：
   - **凡是以骗取受害人资金转账、充值、代付、贷款或实物黄金/礼品卡交割为目标的诱骗事件，无论单应用还是跨平台多阶段链路，一律完整收录**！
   - 重点覆盖：**公域社交引流 → 私域客服聊天诱导 → 端内/跨端收割全链路**（例如：通过小红书、微博、抖音、快手、闲鱼、相亲平台发帖或评论截流 → 添加微信 / QQ 或引导下载小众聊天软件由客服/导师/红娘私聊洗脑 → 引导扫码侧载涉诈或远控软件、进入私域密码直播间、点击钓鱼 H5、唤起正版淘宝/京东/云闪付收银台错位代付、远程锁机勒索、乃至线下购买黄金快递投柜交割），以及单应用内闭环（如假网贷解冻金、掠夺性借贷 SpyLoan、流氓清理软件付费墙等）。
2. **`wiki/[高危权限诱导] Permission Inducement/`**：诱导开启无障碍服务（Accessibility）、突破受限设置/纯净模式、屏幕共享/录屏、设备管理器、默认拨号器、本地 VPN 黑洞、桌面远控（Quick Assist / AnyDesk / 银狐 ValleyRAT）及 IDE / MCP / 浏览器扩展高危权限劫持。
3. **`wiki/[密码框诱导] Credential Phishing/`**：银行与钱包覆盖层（Overlay）、WebView / BitB 伪造单点登录弹窗、Electron `app.asar` 本地篡改向导、AitM 强制降级 Passkey、NFC 贴卡中继窃 PIN、eSIM 换卡钓鱼与混淆短信窃取信用卡 CVV2。
4. **`wiki/[ClickFix命令诱导] ClickFix Inducement/`**：网页假人机验证（Fake CAPTCHA）、乱码/崩溃报错修复（GlitchFix / CrashFix）、资源管理器地址栏粘贴（FileFix）、虚假技术面试及搜索广告伪装终端安装指令，诱导用户在终端或运行框执行恶意命令。

### 2. 样本逆向报告「随事件就近挂载」铁律（取消独立的样本逆向分类文件夹）
- **严禁将“样本逆向报告”单独列为与四大攻击类型并列的一级分类目录**！
- 当某个事件指出了具体涉事应用、包名或样本哈希且我们可从样本库（如 MalwareBazaar）获取时，必须执行静态/逆向剖析，并将结果**直接挂载在对应的 `[事件] <名称>.md` 页面下方**（增设 `### 实测在野样本逆向剖析（直接挂载）` 表格，直观呈现包名、SHA-256、高危权限与关键代码/字符串特征），同时将单包的完整逆向明细 `.md` 存放在该事件所属类别目录内部的附属 `./samples/` 子文件夹下供表格超链接跳转查阅。尚未归属具体事件的泛化样本底稿一律保存在离线层 `corpus/samples/reports/`，不进入 `wiki/`。

### 3. 每个案例最核心的两个还原维度（严禁大模型脑补或润色发挥）
1. **话术诱导维度（Verbatim Persuasion Lures）**：逐字摘录报道截图、警方/监管通报或样本字符串中的**真实原话**（利益诱惑、伪装系统/应用更新、伪装安全核验、故障报错与扣费/征信恐吓）；原文未披露则填 `—`。
2. **行为序列与强迫交互维度（Behavioral Chain & Coercive UI Patterns）**：完整还原从公域引流、客服私聊切端、侧载/进站到端内强迫交互（冷启动阻断、隐藏关闭键、拒后死循环弹窗、黑屏蒙版、故意首次报错重输、唤起正版收银台代付等）及最终资金/凭据收割的真实步骤。

## 二、硬性架构分工：云端大脑 vs. Lanqu 本机手脚

| 角色 | 运行位置 | 职责边界 | 严禁事项 |
| :--- | :--- | :--- | :--- |
| **云端大脑（Cloud Agent + 并行探测子智能体）** | 云端会话 / 每日 06:00 定时任务 | 读取 `frontier.json` → 多跳顺藤摸瓜全网检索 → 提取二阶实体/仓库/样本哈希 → 多源汇聚撰写 v2 `[事件] *.md` 并挂载关联样本剖析 → 更新攻击模式库与信源地图 → 自动同步在线 Quartz 网页 | **严禁单轮停顿反问**；严禁编造原话、哈希或 URL；严禁把金融欺诈窄化为仅单应用 |
| **本机手脚（`HuaWei Lanqu` 工作站）** | `C:\my_huawei\端安全检测智能体\诱骗类调研wiki`（支持云端 MCP 直连） | 仅负责：① 存储 Markdown 与离线原件；② `fetch_web.py` 全文落盘至 `corpus/markdown/`；③ `fetch_sample.py` 下载样本静态提取至 `corpus/samples/reports/` 并挂载至对应事件类别 `samples/`；④ Git 白名单推送 `wiki/` | **严禁将 `corpus/samples/` 二进制木马包或 API 密钥推上 GitHub**；PowerShell 执行 Python 必设 `$env:PYTHONIOENCODING="utf-8"` |

## 三、RSI（递归自我改进）五步连续多跳闭环

1. **前沿出队（Pop Frontier）**：从 `corpus/frontier.json` 读取 `seed_entities`、`bulk_feeds` 与 `blindspots_and_hypotheses`，跳过 `exhausted` 死胡同。
2. **第 1 跳深追（Probe & Sample Pull）**：警情通报仅提软件名而缺交互细节时，同步走「样本库拉包静态剖析线」与「国内外安全实验室深度报告线」，一手网页全文落盘 `corpus/markdown/`。
3. **二阶裂变与第 2..N 跳顺藤摸瓜（Pivot & Snowball）**：从刚获取的报告和样本中提取同源家族、上游 TDS/套件、签名证书或高产作者专栏，写回 `frontier.json` 并立即发起下一跳并行子智能体探测。
4. **事件级合成与样本内嵌挂载（Synthesize & Mount Samples）**：严格遵循 `SCHEMA.md` v2.1 极简表格模板合成或升级 `[事件] *.md`；凡拿到在野样本的事件，直接将样本剖析摘要表与 `./samples/` 详情超链接挂入该事件 `.md`。
5. **策略自进化与网页自动发布（Reflect & Publish）**：更新 `strategy_evolution.md`、`update_source_map.py`、`check_wiki.py`（确保 `Missing files: 0`），并**必须运行 `playbooks/scripts/build_index.py` 从磁盘真实档案重建 `wiki/index.md`**（核对头部计数 = 各分类目录 `[事件]/[APT]` 之和、样本挂载数 = 正文真实 `./samples/` 链接数），同步 `README.md` 分类篇数与 `corpus/frontier.json` 的 `total_events`，最后通过白名单 Git 自动推送更新在线 Quartz 站点。**账实一致是发布前的硬性闸门，禁止只生产内容不回刷账本。**


## AGENTS.md v3.5 增量规则（APT 采集与目录孵化机制）
- 新增 APT 相关案例时，文件名统一使用 `[APT]` 前缀；优先归入匹配的现有手法目录，无法归入既有手法的放入 `wiki/[APT攻击] APT Campaigns/` 收容池，并在总览页中双链登记。
- 每完成 2–3 轮百案批次后，定期复核 `wiki/[APT攻击] APT Campaigns/` 收容池，评估是否将高频典型手法（如零点击漏洞投递、定向武器化载体等）晋升为独立顶层手法目录。
