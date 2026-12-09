# [事件] Phantom Meet 仿冒 Google Meet 音频故障弹窗投递窃密器

* **攻击类型**：ClickFix 剪贴板命令诱导（伪造视频会议麦克风/耳机硬件故障弹窗诱导手工粘贴执行恶意指令，多平台投递窃密木马）
* **活跃时间与地区**：2024-08 – 2024-10（Sekoia 于 2024-10-17 披露，HHS HC3 于 2024-10-29 发布医疗行业安全警报；关联 ClickFix 生态整体自 2024-03 起已通过逾 10 万封钓鱼邮件波及全球数千组织） · 全球范围（重点针对加密货币、Web3、DeFi、NFT 从业者及使用 Google Workspace 的企业组织，Telegram 追踪数据中已观测到波兰受害/测试感染记录）
* **涉事软件与样本**：
  * **仿冒目标与同源诱饵集群**：高仿 Google Meet 视频会议页面（同一黑产分发基础设施还仿冒 Zoom、Google Chrome、Facebook、PDF 阅读器与 PDFSimpli、reCAPTCHA 及多款 Web3 游戏/浏览器/通讯应用）
  * **关联威胁团伙**：俄语加密货币诈骗网络 `Marko Polo` 下属 Traffers 子团队 `Slavic Nation Empire (SNE)`（又名 `Slavice Nation Land`，后端线索涉及 `sparkhash`、`Alexmen`、`web3huntereth`，Telegram 机器人 `#SNE | GMEET OTSTUK`）及 `CryptoLove` 下属子团队 `Scamquerteo Team`
  * **仿冒钓鱼域名与 URL**：`meet[.]google[.]us-join[.]com`、`meet[.]googie[.]com-join[.]us`、`meet[.]google[.]com-join[.]us`、`meet[.]google[.]web-join[.]com`、`meet[.]google[.]webjoining[.]com`、`meet[.]google[.]cdm-join[.]us`、`meet[.]google[.]us07host[.]com`（如 `hxxps://meet[.]google[.]com-join[.]us/wmq-qcdn-orj`、`hxxps://meet[.]google[.]us-join[.]com/ywk-batf-sfh`、`hxxps://meet[.]google[.]us07host[.]com/coc-btru-ays`、`hxxps://meet[.]google[.]webjoining[.]com/exw-jfaj-hpa`）
  * **分发基础设施与 C2**：调度与载荷主机 `77.221.157[.]170`（含 `77.221.157[.]170:3004/server.js`）、`googiedrivers[.]com`、`us18web-zoom[.]us`、`webapizmland[.]com`（`/api/cmdruned` 状态回传）、`carolinejuskus[.]com`（macOS 分发网关，关联 `alienmanfc6[.]com`、`stonance[.]com` 等 20 个共享域名）；StealC C2 `hxxp://95.182.97[.]58/84b7b6f977dd1c65.php`（botnet 标识 `sneprivate24`）；Rhadamanthys C2 `hxxp://91.103.140[.]200:9078/3936a074a2f65761a5eb8/6fmfpmi7.fwf4p`；AMOS Stealer C2 `hxxp://85.209.11[.]155/joinsystem`
  * **恶意家族与 SHA-256 哈希**：
    * 恶意 HTML/HTA 载荷 `fix-error`：`92a8cc4e385f170db300de8d423686eeeec72a32475a9356d967bee9e3453138`
    * `StealC`（`stealc.exe`，经 HijackLoader 加密壳保护）：`a834be6d2bec10f39019606451b507742b7e87ac8d19dc0643ae58df183f773c`
    * `Rhadamanthys`（`ram.exe`，经 HijackLoader 加密壳保护）：`2853a61188b4446be57543858adcc704e8534326d4d84ac44a60743b1a44cbfe`
    * `AMOS Stealer`（`Launcher_v1.94.dmg`，面向 macOS）：`94379fa0a97cc2ecd8d5514d0b46c65b0d46ff9bb8d5a4a29cf55a473da550d5`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒会议链接引流与底层生态协同

* **行为序列与强迫交互**：
  1. 俄语黑产 Traffers 团队（`Slavic Nation Empire (SNE)` 与 `Scamquerteo Team`）通过 Telegram 自动化机器人按模板生成仿冒 Google Meet 会议链接（URL 结构完全模仿真实会议 ID，如 `/wmq-qcdn-orj`、`meet[.]google[.]webjoining[.]com/exw-jfaj-hpa`），并向目标企业员工或 Web3/加密货币从业者定向发送会议邀请引流。
  2. 同一共享分发基础设施自 2024 年 5 月 ClearFake 引入 ClickFix 手法以来，同步演化出仿冒 Google Chrome、Facebook、PDFSimpli 与 reCAPTCHA 等多种网页诱饵，通过被入侵站点或欺诈链接向同一批窃密家族导流，绕过浏览器下载监控与 Google Safe Browsing 检测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段聊天或邮件引流具体正文话术。

![阶段 1 实景（报告原图）：Sekoia 绘制的 2024 年 2–10 月 ClickFix 攻击时间线总览，标注 8 月份利用仿冒 Google Meet 会议页投递 Stealc、Rhadamanthys 与 AMOS Stealer 的集群](../assets/report_screenshots/p4_cf/www-sekoia-com-5a467647d9_e72551b4.png)

#### 阶段 2：高仿 Google Meet 页面伪造麦克风与耳机故障弹窗

* **行为序列与强迫交互**：
  1. 受害者打开钓鱼链接后进入高度还原的 Google Meet 准备入会话面（界面显示黑屏摄像头占位及右侧 `"Ready to join?"` 按钮组）。
  2. 页面主动弹出带有响铃图标的 `"Problems detected"` 故障警告浮窗，谎称系统检测到受害者麦克风与耳机存在连接故障，诱导用户点击弹窗内的 `"Fix It"` 按钮以恢复参会。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Google Meet 会议大厅背景与第一步故障弹窗原话】**
> * `"No camera found"`（未检测到摄像头）
> * `"Ready to join?"` / `"Join now"` / `"Present"` / `"Ask to use Companion mode"`（准备加入？/ 立即加入 / 共享屏幕 / 请求使用伴侣模式）
> * `"Problems detected"`（检测到问题）
> * `"Problems have been detected with your microphone and headset. Click Fix it button and follow steps."`（检测到您的麦克风和耳机存在问题。请点击“Fix it”按钮并按步骤操作。）
> * 按钮标签：`"Fix It"` / `"Try again"`

> **【同源基础设施关联仿冒模板弹窗原话（Chrome / Facebook / PDFSimpli / reCAPTCHA）】**
> * 仿冒 Google Chrome：`"Something went wrong while displaying this webpage. There was an error during the latest update of browser version, causing some web pages to malfunction."`（显示此网页时出错。浏览器版本最新更新期间发生错误，导致部分网页无法正常工作。）
> * 仿冒 Facebook：`"Welcome to Facebook! Here you can make new friends, connect, and build meaningful relationships. ... Press the key combination [Win] + R, then CTRL + V, and press Enter."`
> * 仿冒 PDFSimpli：`"Your browser does not support correct upload files. Please follow the instructions below using the "Fix it" button."`
> * 仿冒 reCAPTCHA：`"Verify You Are Human — Please verify that you are a human to continue."` / `"Verification Steps: 1. Press Windows Button '+' + R 2. Press CTRL + V 3. Press Enter"`

![阶段 2 实景（报告原图）：仿冒 Google Meet 会议主界面弹出两阶段 ClickFix 故障修复弹窗，先提示麦克风耳机异常并诱导点击 Fix It，随后展示快捷键复制粘贴执行引导](../assets/report_screenshots/p4_cf/www-sekoia-com-5a467647d9_546a1b72.png)

![阶段 2 实景（报告原图）：Sekoia 报告同系列 ClickFix 恶意站点截图汇总（涵盖仿冒 Google Chrome、Facebook、PDFSimpli 与 reCAPTCHA 四类诱骗弹窗模板）](../assets/report_screenshots/p4_cf/www-sekoia-com-5a467647d9_635ab52f.png)

#### 阶段 3：跨平台分支诱导（Windows 剪贴板指令注入 vs. macOS 假修复包下载）

* **行为序列与强迫交互**：
  1. **Windows 端 ClickFix 命令诱导**：当受害者点击第一步弹窗的 `"Fix It"` 或后续 `"Try Fix"` 按钮时，网页脚本静默将恶意 `mshta` 远程加载指令（指向 `hxxps://googIedrivers[.]com/fix-error`）写入系统剪贴板，同时切换弹出第二步操作引导框，指导用户按下快捷键调出系统运行窗口、粘贴剪贴板内容并回车执行，从而完全绕开浏览器常规文件下载与安全拦截机制。
  2. **macOS 端重定向投递**：当系统识别访客为 macOS 设备时，点击 `"Try Fix"` 会触发向 `hxxps://carolinejuskus[.]com/kusaka.php?call=launcher` 发起 GET 请求，服务端利用 HTTP `Location` 响应头进行二次跳转验证（过滤安全扫描器与爬虫流量），最终下发伪装为会议修复启动器的恶意磁盘映像 `Launcher_v1.94.dmg`。
* **真实诱骗原话 / 界面文案**：

> **【第二步快捷键强迫交互弹窗原话】**
> * `"Problems detected"`（检测到问题）
> * `"Press the key [Windows] and then CTRL + V, then press Enter."`（按下 Windows 徽标键并按 CTRL + V，随后按 Enter。）
> * 按钮标签：`"Try Fix"` / `"Try again"`

#### 阶段 4：多载荷窃密木马投放、公网回传与黑产协同追踪

* **行为序列与强迫交互**：
  1. **Windows 端载荷解链与执行**：受害者粘贴执行后，系统拉取包含混淆 VBScript 的 HTA 文件 `fix-error`。该脚本首先终止父进程 `mshta.exe` 以隐匿异常进程树，随后利用系统内置工具 `bitsadmin` 从 `us18web-zoom[.]us` 下载并执行两款经 HijackLoader 加密壳保护的窃密器——`StealC`（`stealc.exe`）与 `Rhadamanthys`（`ram.exe`）。延迟 2 秒后，脚本查询 `api.ipify[.]org` 获取受害者公网 IP 并连同执行状态回传至 `webapizmland[.]com/api/cmdruned`。
  2. **macOS 端窃密落地**：受害者运行 `Launcher_v1.94.dmg` 后感染 `AMOS Stealer`，将窃取的浏览器凭证、系统密钥链与加密钱包数据回传至 C2 `85.209.11[.]155/joinsystem`。
  3. **黑产后端战果统计与分赃**：部署于 `77.221.157[.]170:3004/server.js` 的后端服务连接 MongoDB 读取推广成员（Worker）档案，在访客访问钓鱼页及成功触发下载时实时向两个 Telegram 机器人（含 `#SNE | GMEET OTSTUK`）推送感染国家、设备与成员归属统计。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的额外弹窗或界面文字。

---

### 真实样本静态逆向与代码对抗特征

* **防分析与反爬虫分段重定向（macOS 网关）**：`carolinejuskus[.]com` 等 20 个共享域名在 `/kusaka.php?call=launcher` 接口采用一次性 HTTP `Location` 动态跳转机制（二次路径含随机哈希参数 `load.<md5>.php?call=launcher`），阻断非正常浏览器会话的静态抓取与安全产品扫描。
* **白工具链脱离浏览器落地（Windows HTA/VBS）**：`fix-error` HTA 载荷内嵌混淆 VBScript，执行后立即结束宿主 `mshta.exe` 进程并使用 `bitsadmin` 异步下载二次载荷，避免浏览器写入 Zone.Identifier 下载拦截流程；最终载荷 `stealc.exe` 与 `ram.exe` 均经 `HijackLoader` 加壳对抗静态特征查杀。
* **多团伙共享 Landing Project 架构**：Sekoia 对 HTML 标题、文本、Favicon 与被动 DNS 的聚类表明，`SNE` 与 `Scamquerteo` 复用同一套前端仿冒模板与后端统计系统（MongoDB + Telegram Bot API 实时回传），面向多品牌（Meet/Zoom/Web3 应用）按配置快速克隆。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ClickFix tactic: The Phantom Meet Infostealer Campaign - Sekoia](https://www.sekoia.com/blog/clickfix-tactic-the-phantom-meet)
  * [ClickFix Attacks Sector Alert - HHS](https://www.hhs.gov/sites/default/files/clickfix-attacks-sector-alert-tlpclear.pdf)
