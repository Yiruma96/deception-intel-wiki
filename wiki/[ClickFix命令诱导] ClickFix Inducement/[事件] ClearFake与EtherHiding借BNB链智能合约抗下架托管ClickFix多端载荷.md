# [事件] ClearFake与EtherHiding借BNB链智能合约抗下架托管ClickFix多端载荷

* **攻击类型**：水坑挂马与多渠社工诱骗 / EtherHiding 区块链合约托管与 ClickFix 命令诱导
* **活跃时间与地区**：2023 年 10 月首次披露 EtherHiding 技法，2024 年 3–10 月 ClickFix 爆发，2025 年 5 月 – 2026 年 6 月 ClearFake 持续借 BSC 测试网智能合约长期存活（单组 4 个合约稳定运行逾 1 年）· 全球范围（含瑞士企业访问本地休闲 WordPress 站点遇袭、GitHub 通知波及全球至少 300 家组织、乌克兰政企目标，覆盖 Windows 与 macOS）· 定量指标：Proofpoint 统计 2024 年 3–10 月监测到的 ClickFix 活动在 9 月达到 15 起峰值（10 月 11 起、5 月 10 起），单轮 GitHub 通知行动波及 ≥ 300 家机构；Trend Micro 测得 4 个 BSC 测试网合约持续运作超 1 年，单台 Windows 受害终端在伪造 FileZilla 目录释放 38 个运行组件并经 `libvlccore.dll`（`.reloc` 节区提取 4.29 MB 加密体）侧加载窃密载荷。
* **涉事软件与样本**：核心活动簇为 ClearFake（早期亦涉 TA571、TA578、UAC-0050 及朝鲜关联团伙 UNC5342 采用同技法）；BNB Smart Chain（BSC）测试网 4 个恶意合约（均由同一钱包 `0xd71f4cdC84420d2bd07F50787B4F998b4c2d5290` 部署，经公共 RPC `bsc-testnet-rpc.publicnode[.]com` 调用）：入口与平台分流合约 `0xA1decFB75C8C0CA28C10517ce56B710baf727d2e`（2025-05-26）、受害状态追踪合约 `0xf4a32588b50a59a82fbA148d436081A48d80832A`（2025-06-18）、Windows 载荷合约 `0x46790e2Ac7F3CA5a7D1bfCe312d11E91d23383Ff`（2025-09-24）、macOS 载荷合约 `0x68DcE15C1002a2689E19D33A3aE509DD1fEb11A5`（2025-09-30）；伪装载体与仿冒品牌包括被黑 WordPress 站点（瑞士休闲网站内联注入脚本）、Google Chrome `"Aw, Snap!"` 崩溃弹窗、Google reCAPTCHA（基于开源 `reCAPTCHA Phish`）、GitHub 安全告警通知（`github-scanner[.]com/l6E.exe`）、瑞士电商平台 Ricardo（`ricardo[.]aljiri[.]es`）、Microsoft Word/物流财务文档 HTML 附件（`Report_*.html` / `scan_doc_*.html`）、ChatGPT 恶意广告站 `promtcraft[.]online`；外连辅助与监测服务包括 `ip-info.ff.avast[.]com/v2/info`、Yandex Metrika（`99162160`，`mc.yandex[.]ru/metrika/tag.js`）、`download2324.mediafire[.]com`、`api.github[.]com`、`registry.npmjs[.]org`、`pypi[.]org`；最终投递恶意家族包括 SectopRAT、ACRStealer（内存模块 `put34b.camp`、`_remote_debugging.pyd` 与 `vlc.exe`/`libvlc.dll`/`libvlccore.dll` 侧加载）、Lumma Stealer（`d9ab6cfa60cc75785e31ca9b5a31dae1c33022bdb90cb382ef3ca823c627590d`、`d737637ee5f121d11a6f3295bf0d51b06218812b5ec04fe9ea484921e905a207`）、AsyncRAT（`5d5b4f259ef3b3d20f6ef1a63def6dee9326efe2b7b7b7e474008aa978f1f19b`、`e726d3324ca8b9a8da4d317c5d749dd0ad58fd447a2eb5eee75ef14824339cd5`）、DarkGate、DanaBot、NetSupport RAT、Brute Ratel C4、Latrodectus、XWorm（`185[.]147[.]124[.]40:4404`）、Lucky Volunteer。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：水坑站点内联挂马与多渠道社工引流

* **行为序列与强迫交互**：
  1. **合法 WordPress 站点水坑挂马与链上拉取（ClearFake / EtherHiding）**：受害企业员工正常浏览瑞士某合法休闲主题 WordPress 网站时，页面 `<head>` 第 146 行被植入一段以 `data:text/javascript;base64` 内联编码的恶意脚本。该脚本不连接任何传统恶意载荷域名，而是直接向 BSC 测试网公共 RPC 节点（`bsc-testnet-rpc.publicnode[.]com`）发起 `eth_call` 查询，从智能合约 A 拉取下一阶段分发逻辑。
  2. **跨行业多载体 ClickFix 泛化投递（Proofpoint 观测）**：除水坑被黑网页外，2024 年下半年大量团伙复用 ClickFix 展开广撒网或定向投毒，包括：
     * **GitHub 通知滥用（2024-09-18）**：在 GitHub 仓库评论/提 Issue 触发官方邮件通知，附带伪造 GitHub 安全漏洞告警链接指向假站，波及全球至少 300 家组织；
     * **德语假电商与邮件纯文本诱骗（2024-09）**：冒充瑞士 Ricardo 发送假验证链接（投递 AsyncRAT/PureLog）；另以无附件无链接纯文本邮件冒充安全代理（`Security Agent`）诱导手工复制更新命令释放 NetSupport RAT；
     * **商务主题 HTML 附件与恶意广告（2024-09 至 10 月）**：以 `Report_` / `scan_doc_` 开头 HTML 附件投递 Brute Ratel C4 与 Latrodectus；在大型科技站 Outbrain 广告位投放 ChatGPT 诱饵导流至 `promtcraft[.]online` 投递 XWorm；以及 UAC-0050 以乌克兰语邮件配合压缩 HTML 投放 Lucky Volunteer。
* **真实诱骗原话 / 界面文案**：

> **【邮件与广告引流诱骗原文（Proofpoint）】**
> * `"Important Software Update: Action Required."`（9 月 5 日 NetSupport 邮件主题：重要软件更新：需要采取行动。）
> * `"Unlock the Power of ChatGPT"`（10 月 Outbrain 恶意广告引流标语：解锁 ChatGPT 的力量）

![阶段 1 实景（报告原图）：2024 年 3 月至 10 月全球监测到的 ClickFix 攻击活动月度数量变化趋势](../assets/report_screenshots/p4_cf/www-proofpoint-com-8d76d717ce_4d0e95f1.png)

---

#### 阶段 2：沙箱逃逸甄别、防重放状态核验与 OS 定向弹窗渲染

* **行为序列与强迫交互**：
  1. **浏览器自动化与本地沙箱筛除**：智能合约 A 返回的脚本首先执行 `isHeadless()`（核查 `webdriver`、HeadlessChrome、PhantomJS、Puppeteer、Playwright 等 7 项特征）与 `isLocalhost()`（结合 Avast 接口获取真实公网出口 IP 排除内网/本地沙箱）。若检测到分析环境则打印 `"stop watching us :)"` 并静默中止。
  2. **按系统分派链上专属界面并核验历史**：脚本通过 `userAgent` 与 `userAgentData.platform` 识别访客系统，Windows 跳转读取**智能合约 B**，macOS 跳转读取**智能合约 C**。随后调用 `getUserID()` 查询公网 IP 写入有效期 2 天的 `cjs_id` Cookie，并访问**智能合约 D** 的 `isGoalReached(uuid)` 接口确认该目标此前是否已被成功攻破（若已成功则跳过弹窗以防反复暴露）。
  3. **全屏假报错或两步式假人机验证**：页面向真实目标弹出覆盖层，早期 ClearFake 高度仿冒 Google Chrome `"Aw, Snap!"` 崩溃报错要求安装根证书；2024 年末至 2026 年主流变体则先展示带 Google 徽标的两步式 `reCAPTCHA` 检查框（`私はロボットではありません` / `"Verify You Are Human"`），诱导用户点击完成前置交互动作。
* **真实诱骗原话 / 界面文案**：

> **【ClearFake 早期仿冒 Google Chrome 假报错弹窗文案（Proofpoint）】**
> * `"Aw, Snap! Something went wrong while displaying this webpage."`（哦豁，崩溃了！显示此网页时出错。）
> * `"To display this web page correctly, please install the root certificate. Click the 'Fix it' button and follow the further instructions."`（为正确显示此网页，请安装根证书。点击“修复”按钮并按后续指引操作。）
>
> **【通用 ClickFix 验证按钮与假人机验证文案（Proofpoint / Trend Micro）】**
> * `"Verify You Are Human"` / 「私はロボットではありません」（请验证您是人类 / 我不是机器人）
> * `"Solution"` / `"How to fix"`（解决方案 / 如何修复）

---

#### 阶段 3：剪贴板静默劫持与终端/运行框强迫自感染

* **行为序列与强迫交互**：
  1. **点击瞬间静默覆写剪贴板**：受害者点击 `Copy` 按钮、假修复按钮或 `reCAPTCHA` 复选框瞬间，页面通过 `navigator.clipboard.writeText()`（或剪贴板劫持脚本）将恶意命令写入系统剪贴板；部分变体还在命令末尾附加伪造验证码编号注释，防止受害者在狭小的 `Win+R` 运行框内察觉隐藏载荷。
  2. **分平台“自助修复”强迫操作指引**：页面随即切换至第二面板，给出极其具体的按键操作步骤：
     * **Windows 端**：早期引导右键开始菜单打开 Windows PowerShell 右键粘贴执行，近期则多引导按下 `Win + R` 打开“运行”对话框粘贴并回车（经由 Windows `WebClient` 服务从远程路径无落盘拉取扩展名为 `.camp` 的恶意 DLL）；
     * **macOS 端**：引导打开“应用程序 → 实用工具 → 终端”，按 `Command + V` 粘贴后敲击回车，执行一段伪装 `macOS 10.15.7` 标识的远程脚本拉取指令（macOS 版载荷还额外植入 Yandex Metrika 计数器 `99162160` 实时采集点击热图与跳出率）。
* **真实诱骗原话 / 界面文案**：

> **【ClearFake Windows 假修复分步指引原文（Proofpoint 截图实录）】**
> * `"Copy the code"`（复制代码）
> * `"1. Right-click the Start button and run 'Windows PowerShell' ('Windows Terminal'). 2. Right-click in the console window. Wait for the operation to complete and reload the page."`（1. 右键点击“开始”按钮并运行“Windows PowerShell”（“Windows 终端”）。2. 在控制台窗口中右键点击粘贴。等待操作完成并重新加载页面。）
>
> **【ClearFake macOS 假验证终端操作指引原文（Trend Micro）】**
> * `"ご利用のMacで「ターミナル」アプリを開きます（アプリケーション ＞ ユーティリティ ＞ ターミナル）。"` / `"開かれた検証ウィンドウ上で、Command + V を押します。"` / `"Enterキーを押して、完了します。"`（在您的 Mac 上打开“终端”应用（应用程序 > 实用工具 > 终端）。在打开的验证窗口中按 Command + V。按 Enter 键完成。）

![阶段 3 实景（报告原图）：ClearFake 早期高仿 Google Chrome 崩溃报错与 PowerShell 命令复制诱导弹窗](../assets/report_screenshots/p4_cf/www-proofpoint-com-8d76d717ce_92d851f5.png)

---

#### 阶段 4：无文件内存窃密、DLL 侧加载驻留与链上状态回写

* **行为序列与强迫交互**：
  1. **WebClient 无落盘内存注入窃密（Trend Micro 案）**：Windows 受害者在运行框粘贴执行后，激活 `WebClient` 服务从远端直接将 `put34b.camp` 载入内存并由 `rundll32.exe` 宿主持有；随后借助 `dllhost.exe` 向正在运行的 `chrome.exe` 与 `msedge.exe` 创建远程线程注入 `_remote_debugging.pyd` 模块窃取浏览器凭据。
  2. **多通道远控与信息窃密集群落地**：紧接着在 `%LOCALAPPDATA%\FileZilla\Data\DC80D99D\` 部署独立便携版 Python 3.15（含 `pythonw.exe` 与 `helper.py` 等 38 个文件）运行具备“隐形第二桌面”浏览器会话劫持能力的 **SectopRAT**（并以 MediaFire 作为备用数据回传信道）；同时在 `%LOCALAPPDATA%\Mozilla\Firefox\361e6e66.default\` 放置合法 `vlc.exe`、`libvlc.dll` 与恶意代理 `libvlccore.dll`，利用 DLL 侧加载从 `.reloc` 节区解密运行 **ACRStealer**，全面收割浏览器密码、信用卡、Cookie、加密钱包、Discord/Telegram 会话与 Steam/VPN/FTP 凭据。
  3. **向智能合约回写“战果”并擦除页面 DOM**：载荷触发成功后，恶意链路调用智能合约 D 的 `addtoList(string)` 将受害者公网 IP 写入链上，后续页面查询 `isGoalReached(uuid)` 返回成功后自动清除页面上的 ClickFix 覆盖层，同时在链上实时累计统计受害战果。在 Proofpoint 追踪的其他 ClickFix 变体中，亦观测到类似收割链路通过 `MSHTA` / `RegAsm` / `SharpHide` 或 `Bits` 传输持久化投递 Lumma Stealer、XWorm、Brute Ratel C4、Latrodectus 等载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的施害方交互文案（成功后自动移除伪造弹窗覆盖层以隐匿痕迹）。

---

### 真实样本静态逆向与代码对抗特征

* **EtherHiding 链上抗下架与去中心化状态机（Trend Micro）**：
  * **无外部域名依赖与 ABI 手写解析**：被篡改 WordPress 页面的初始脚本以 `data:text/javascript;base64` 内联形式注入 HTML，经字符串池 `_0x4e2e()` 与校验和驱动的运行时数组洗牌保护，不依赖任何第三方 Web3 库即自行构造符合 EVM ABI 编码规范的字节偏移解析器，通过标准 JSON-RPC `eth_call` 请求公共 BSC 测试网 RPC 调用合约 `get()`（选择器 `0x6d4ce63c`），且在 `.catch(() => {})` 中完全静默吞掉通信错误。
  * **免费测试网“零成本”热更新**：4 个合约结构极简，均仅暴露 `owner()`、受权写入 `set()`（选择器 `0x4ed3885e`）与公开读取 `get()`，部署于需零成本水龙头代币即可交互的 BSC 测试网，既规避主网成本，又彻底免疫传统域名封禁、服务器查扣与流量 Sinkhole 处置；一旦攻击者调用 `set()` 发起一笔链上交易，所有被黑水坑站点即时同步切换最新载荷。
  * **链上感染账本闭环**：合约 D 通过 `isGoalReached(uuid)` 与 `addtoList(string)` 实现基于公网 IP 的去重与跨站追踪，在链上透明记录全球受害节点同时防止同一受害者多次看到诱骗框触发警觉。
* **端侧反沙箱、无文件加载与侧加载对抗**：
  * **双阶段浏览器环境探测**：在呈现弹窗前通过 `isHeadless()` 检测 7 项自动化浏览器属性，并借 `ip-info.ff.avast[.]com/v2/info` 判断公网出口防止在本地或内网测试环境运行；macOS 版更叠加 `eval(atob(...))` 动态加载 Yandex Metrika 采集用户交互热图。
  * **非标后缀内存驻留与代理 DLL 侧加载**：避开 `.dll` 高危后缀采用 `.camp` 拉取并直接驻留内存，利用 `rundll32.exe` 触发 `PROCESS_CREATE_REMOTETHREAD` 注入主流浏览器；同时以合法 `vlc.exe` 搭配伪造代理 `libvlccore.dll`（将原始请求透传至真实 `libvlc.dll`，后台解密自身 `.reloc` 节区 4.29 MB 加密载荷释放 ACRStealer）实现强隐蔽持久化窃密。
* **防御与检测要点（原则性缓解）**：
  * **网关与服务面收敛**：在企业网络出口监控并拦截非业务必需的区块链 JSON-RPC 通信（尤其是针对 `bsc-testnet-rpc.publicnode[.]com` 等测试网节点发起的 `eth_call` 请求）；在终端禁用非必要的 Windows `WebClient` 服务并限制普通用户调起 `Win+R` 运行框或通过浏览器剪贴板写入执行系统命令。
  * **进程与加载异常审计**：在端点侧重点监控浏览器关联的 `rundll32.exe` 携带 UNC 路径参数、非标准路径下的 `vlc.exe` 异常侧加载、`dllhost.exe` 对浏览器进程创建远程线程，以及 `%LOCALAPPDATA%` 非官方目录（如伪造的 FileZilla/Firefox 路径）释放便携式 Python 运行时。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Proofpoint: ClickFix Social Engineering Floods Threat Landscape](https://www.proofpoint.com/us/blog/threat-insight/security-brief-clickfix-social-engineering-technique-floods-threat-landscape)
  * [Trend Micro: Smart Contracts for Command-and-Control (ClearFake)](https://www.trendmicro.com/ja_jp/research/26/f/smart-contracts-for-command-and-control.html)
