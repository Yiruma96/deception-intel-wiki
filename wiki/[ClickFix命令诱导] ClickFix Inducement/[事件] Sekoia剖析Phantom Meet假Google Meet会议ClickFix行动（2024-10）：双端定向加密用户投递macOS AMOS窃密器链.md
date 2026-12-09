# [事件] Sekoia剖析Phantom Meet假Google Meet会议ClickFix行动（2024-10）：双端定向加密用户投递macOS AMOS窃密器链

* **攻击类型**：高危权限诱导 · ClickFix 命令诱导与仿冒视频会议社会工程学（跨平台信息窃密）
* **活跃时间与地区**：2024 年 10 月 17 日 Sekoia TDR 披露（macOS 端 `/kusaka.php` 分发链路自 2024 年 5 月起活跃） · 面向全球加密货币、Web3、DeFi、NFT 用户及 Google Workspace 使用者（监测到波兰等地感染/测试记录）
* **涉事软件与样本**：归属俄语网络犯罪生态两大引流团伙 `Slavic Nation Empire (SNE)`（`Marko Polo` 子团队，关联僵尸网络 `sneprivate24`、成员代号 `sparkhash`/`Alexmen`）与 `Scamquerteo Team`（`CryptoLove` 子团队）；仿冒 Google Meet（代表域名 `meet[.]google[.]com-join[.]us`、`meet[.]google[.]webjoining[.]com` 等，同源基础设施另仿冒 Zoom、PDF 阅读器及 Web3 游戏/应用）；恶意家族包括 Windows 端经 `HijackLoader` 保护的 `Stealc`（`stealc.exe`）与 `Rhadamanthys`（`ram.exe`）、首阶段混淆 HTA 文件 `fix-error`，以及 macOS 端 `Atomic macOS Stealer (AMOS)`（`Launcher_v1.94.dmg`）；代表性中转与统计域含 `googiedrivers[.]com`、`carolinejuskus[.]com`、`webapizmland[.]com`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：黑产引流与高仿 Google Meet 会议链接分发

* **行为序列与强迫交互**：
  1. `Slavic Nation Empire (SNE)` 与 `Scamquerteo` 的引流成员（Traffers）借助 Telegram 机器人一键生成高仿 Google Meet 钓鱼页面，URL 路径严格仿照官方三段式会议码结构（如 `/wmq-qcdn-orj`）。
  2. 攻击者将伪造会议邀请定向发送给加密货币、Web3、DeFi 及 NFT 领域目标，并由后端服务结合 MongoDB 与 Telegram 机器人（如 `#SNE | GMEET OTSTUK`）实时追踪页面访问与载荷投递转化数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体社交邀约原话。

#### 阶段 2：假音视频故障弹窗与 ClickFix 交互诱导

* **行为序列与强迫交互**：
  1. 受害者打开高仿 Google Meet 会议首页后，页面立即弹出伪造的麦克风与耳机技术故障提示窗。
  2. 弹窗以快速排除会议设备故障为由，引导用户点击“尝试修复”按钮并按快捷键提示完成剪贴板粘贴与执行操作。
* **真实诱骗原话 / 界面文案**：

> **【假 Google Meet 故障弹窗界面文案（原文披露关键元素）】**
> * `"Try Fix"`（尝试修复）
> * `"Press the key combination"`（按下组合键）
> * `"CTRL+V"`
>
> **【原文转述话术】**
> * 仿冒 Google Meet 首页弹出窗口谎称用户的麦克风与耳机出现技术问题，诱导受害者点击修复按钮并借助快捷键将修复指令粘贴执行。

#### 阶段 3：双端分流投递（Windows 剪贴板执行链 / macOS 重定向投递链）

* **行为序列与强迫交互**：
  1. **Windows 投递链**：用户点击 `"Try Fix"` 后，网页自动将调用系统 `mshta` 加载远程 HTA 页面的指令写入剪贴板；用户在引导下手动粘贴执行后，脱离浏览器下载与安全浏览（Safe Browsing）拦截。HTA 内嵌的混淆 VBScript 运行后先结束父进程 `mshta.exe`，再借助系统传输工具下载 `stealc.exe` 与 `ram.exe`，并查询受害者公网 IP 连同执行状态回传至控制端。
  2. **macOS 投递链**：用户点击 `"Try Fix"` 后，浏览器先请求部署于共享分发域名的 `/kusaka.php` 入口以过滤安全扫描与爬虫流量，再根据响应头重定向至动态路径下载名为 `Launcher_v1.94.dmg` 的恶意安装包。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面话术。

#### 阶段 4：窃密木马落地与加密资产收割

* **行为序列与强迫交互**：
  1. Windows 端运行的 `Stealc` 与 `Rhadamanthys` 分别连接对应 MaaS 窃密器 C2 节点，窃取主机敏感凭据与浏览器数据。
  2. macOS 端运行的 `AMOS Stealer` 连接其 C2 接口完成主机注册并实施窃密；所属黑产套件同步集成资产清空工具（drainers）与自动化脚本，进一步针对受害者加密货币与 Web3 资产展开变现。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **Windows 端无下载执行与混淆脚本链**：通过剪贴板诱导用户触发 `mshta` 执行远程混淆 HTA/VBScript，有效规避浏览器下载审查；脚本运行时主动终止自身父进程以压缩进程树溯源痕迹，并同时拉取双份经 `HijackLoader` 保护的商业窃密载荷。
* **macOS 端共享流量过滤层**：多个攻击团伙共用以 `/kusaka.php` 为特征的重定向分发基础设施，对访问请求执行筛选后才通过两跳 HTTP 跳转下发 `AMOS` 镜像，提高对抗自动化检测与沙箱抓取的隐蔽性。
* **黑产后端遥测与模板复用架构**：服务器侧部署连接 MongoDB 的 Node.js 后端模块，在访问与载荷下载节点向 Telegram 机器人自动推送按引流成员归类的统计战报；`SNE` 与 `Scamquerteo` 共享完全一致的仿冒 Google Meet 模板与底层分发资源，呈现出成熟的第三方黑产供应链分工特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ClickFix tactic: The Phantom Meet Infostealer Campaign - Sekoia](https://blog.sekoia.io/clickfix-tactic-the-phantom-meet)
