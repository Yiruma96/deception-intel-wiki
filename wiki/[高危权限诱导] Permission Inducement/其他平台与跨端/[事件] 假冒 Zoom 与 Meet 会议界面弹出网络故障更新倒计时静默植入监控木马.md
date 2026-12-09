# [事件] 假冒 Zoom 与 Meet 会议界面弹出网络故障更新倒计时静默植入监控木马

* **攻击类型**：高危权限与执行诱导 · 仿冒主流视频会议界面及 Microsoft Store 诱装滥用型合法商业监控软件（涉及初始访问、执行与持久化策略）
* **活跃时间与地区**：2026 年 2 月（Zoom 仿冒域名注册于 2026-02-16，报告发布于 2026-02-24，Google Meet 变体截至 2026-02-26 仍活跃） · 面向全球 Windows 视频会议与求职面试用户；从点击链接到静默落地全程不足 30 秒，安全研究共收集到 14 个共享同一二进制哈希的不同 MSI 命名变体（含两个在野直采样本）
* **涉事软件与样本**：伪装应用为 Zoom Workplace 与 Google Meet（虚假发布者 `"Google Meet Video Communications, Inc."`，沙箱中另见 `AdobeReader_agent` 等前缀）；钓鱼域名为 `uswebzoomus[.]com`（已由 Namecheap 关停）与 `googlemeetinterview[.]click`；被滥用合法商业软件为 Teramind Hidden Agent v26.3.3403（厂商声明与攻击活动无关）；在野安装包名为 `zoom_agent_x64_s-i(__941afee582cc71135202939296679e229dd7cced) (1).msi` 与 `teramind_agent_x64_s-i(__06a23f815bc471c82aed60b60910b8ec1162844d).msi`；共享哈希 SHA-256：`644ef9f5eea1d6a2bc39a62627ee3c7114a14e7050bafab8a76b9aa8069425fa`，MD5：`AD0A22E393E9289DEAC0D8D95D8118B5`；C2 路由域名 `rt.teramind.co`；固定隐藏目录 `C:\ProgramData\{4CEC2908-5CE4-48F0-A717-8FC833D8017A}`；高危权限为 `LocalSystem` 级持久化服务（`tsvchst`、`pmon`）及内核过滤驱动（`tm_filter.sys`、`tmfsdrv2.sys`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒会议候场界面并人为制造“网络故障”焦虑

* **行为序列与强迫交互**：
  1. 受害者点击经由邮件、聊天工具或日历发来的钓鱼会议链接（如 `uswebzoomus[.]com/zoom/` 或 `googlemeetinterview[.]click`），进入高仿 Zoom / Google Meet 候场室；页面加载即向攻击者回传访客到达信号。
  2. 为规避自动化安全扫描器检测，页面仅在检测到真实用户点击或按键交互后才启动会议剧本：三名预设虚假参会者（`"Matthew Karlsson"`、`"James Whitmore"`、`"Sarah Chen"`）伴随逼真入会提示音依次加入，后台循环播放预录音频（`conversation-1.mp3`、`conversation-2.mp3`）。
  3. 主视频画面硬编码常驻且无法关闭的 `"Network Issue"` 告警，并故意配合卡顿音画制造客户端异常错觉，为后续更新弹窗做心理铺垫。
* **真实诱骗原话 / 界面文案**：

> **【伪造会议主界面硬编码故障告警】**
> * `"Network Issue"`（网络故障）

#### 阶段 2：不可关闭更新倒计时与仿冒 Microsoft Store 自动下载

* **行为序列与强迫交互**：
  1. 会议画面出现 10 秒后，页面弹出无关闭按钮的强制更新提示框，并启动 5 秒倒计时。
  2. 倒计时归零瞬间，网页在未征询用户许可的情况下通过后端 PHP 接口（`/zoom/process.php?download=1` 或 `/Windows/download.php`）自动下载伪装 MSI 安装包，并同步跳转至攻击者自托管的高仿 Microsoft Store 界面（`/zoom/microsoft-store.html` 或 `/Windows/microsoft-store.php`）。
  3. Zoom 变体在仿冒商店页展示 `"Zoom Workplace"` 正在 `"Installing"` 的旋转动画；Google Meet 变体展示虚假开发商发布的 `"Google Meet for Meetings"` 与 `"Starting download..."` 按钮，掩护下载目录中的 Teramind MSI 文件。
* **真实诱骗原话 / 界面文案**：

> **【强制更新倒计时弹窗文案】**
> * `"Update Available — A new version is available for download."`（有可用更新——新版本可供下载。）
>
> **【仿冒 Microsoft Store 掩护界面文案】**
> * Zoom 变体：`"Zoom Workplace"` / `"Installing"`（正在安装）
> * Google Meet 变体：`"Google Meet for Meetings"` / `"Published by Google Meet Video Communications, Inc."`（由 Google Meet Video Communications, Inc. 发布） / `"Starting download..."`（正在开始下载……）

![阶段 2 实景（报告原图）：Zoom 变体跳转至高仿 Microsoft Store 界面并显示 Zoom Workplace 正在安装动画以掩护 MSI 静默下载](../../assets/report_screenshots/p1_perm/www-malwarebytes-com-2cd58236e5_bd661cc2.png)

![阶段 2 实景（报告原图）：Google Meet 变体仿冒 Microsoft Store 界面与虚假开发商信息，右上角浏览器下载框暴露 teramind_agent MSI 文件](../../assets/report_screenshots/p1_perm/www-malwarebytes-com-dd046bae83_fed35ba7.png)

![阶段 2 实景（报告原图）：Fiddler 抓包证实 uswebzoomus.com 加载循环会话音频、跳转伪造商店页并下发嵌入攻击者实例 ID 的 MSI 安装包](../../assets/report_screenshots/p1_perm/www-malwarebytes-com-dd046bae83_2c7b305b.png)

#### 阶段 3：诱使运行 MSI 安装包并静默完成高权限隐身部署

* **行为序列与强迫交互**：
  1. 受害者误以为系官方更新组件，从浏览器下载目录运行该 `.msi` 文件；安装包执行过程不展示常规消费级软件安装向导。
  2. 安装器默认开启商业监控软件的隐身模式（`TMSTEALTH = 1`），安装完毕后不在任务栏、系统托盘或 Windows 应用列表中留下可见入口，并自动清理临时解包目录抹除痕迹。
  3. 系统后台在隐藏路径 `C:\ProgramData\{4CEC2908-5CE4-48F0-A717-8FC833D8017A}` 释放核心组件（默认二进制名 `dwm.exe`），并注册 `LocalSystem` 最高权限服务与内核过滤驱动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：持续回连控制端并全面监控宿主机操作

* **行为序列与强迫交互**：
  1. 服务启动后数秒内，代理程序开始以约 11 秒为周期持续解析并回连控制路由域名 `rt.teramind.co`，将主机名、当前账户、键盘布局及区域配置绑定至攻击者专属实例 ID。
  2. 借助合法商用监控代理的完整能力，攻击者在受害者毫无察觉的情况下持续记录击键、定时截屏、采集剪贴板内容、追踪浏览网页与打开的应用，并监控邮件及文件活动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **单二进制多租户文件名参数化机制**：Zoom 与 Google Meet 两个变体的 MSI 安装包逐字节完全一致，却能将受害主机绑定到不同攻击者账户。原因在于 MSI 内嵌的 `.NET` 自定义动作（`ReadPropertiesFromMsiName`）在安装时解析自身文件名中的 `s-i(__<40位十六进制串>)` 字段，动态覆写默认 `TMINSTANCE` 值；攻击者仅需重命名文件即可规模化复用同一合法签名安装包。
* **四阶段安装校验与外联门禁**：安装包依托 WiX 托管自定义动作顺序执行参数解析、历史代理查重、参数校验及 C2 连通性预检（`CheckHosts`）。若预检无法连通 `rt.teramind.co`，安装过程会直接以 1603 错误码中止，客观上使隔离沙箱与严格限制出站流量的企业网络难以触发完整安装行为。
* **商用隐身能力滥用与双服务自愈持久化**：安装包同时具备调试与分析环境检测逻辑，并注册两个仿冒系统名称的 `LocalSystem` 服务——自启主服务 `tsvchst`（显示名 `Service Host`）与辅助服务 `pmon`（显示名 `Performance Monitor`），两者均配置故障自动重启恢复机制，配合内核过滤驱动与代理隧道选项（支持加密传输及 SOCKS5/HTTP 代理）显著增加端侧与网络侧检测难度。
* **架构级防御要点**：鉴于合法商用监控工具本身不易触发传统静态查杀，终端策略应结合上下文限制从浏览器下载目录直接执行未授权 MSI 安装包，重点监测固定 GUID 隐藏目录、异常 `LocalSystem` 伪装服务及非企业个人终端上的监控类内核驱动加载。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Fake Zoom meeting "update" silently installs unauthorized version of monitoring tool abused by cybercriminals to spy on victims - Malwarebytes](https://www.malwarebytes.com/blog/scams/2026/02/fake-zoom-meeting-update-silently-installs-surveillance-software)
  * [Fake Zoom and Google Meet scams install Teramind: A technical deep dive - Malwarebytes](https://www.malwarebytes.com/blog/threat-intel/2026/02/fake-zoom-and-google-meet-scams-install-teramind-a-technical-deep-dive)
