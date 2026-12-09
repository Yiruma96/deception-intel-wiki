# [事件] Brandefense 2026年11月披露HookBot（CSIRT KNF追踪）在野ODF银行木马借无障碍与黑屏VNC通过dispatchGesture远程盗刷链

* **攻击类型**：移动银行木马与商品化恶意基础设施（Android Banking Trojan / On-Device Fraud，ODF）— 派生自 Ermac 与 Hook 源码，借助侧载绕过受限设置并诱导授予无障碍服务权限，结合面板下发动态 WebView HTML 覆盖层窃密、PIN/助记词/OTP 拦截及黑屏遮罩下的实时 VNC 投屏 + `dispatchGesture` 远程点击盗刷
* **活跃时间与地区**：2025 年 7 月至 2026 年 11 月（Brandefense ODIN Research 在截至 2026 年 11 月 18 日的两周观测窗口内测绘全球商品化 RAT 与移动面板基础设施，于 2026 年 11 月 21 日发布报告；波兰金融监管部门应急响应团队 CSIRT KNF 此前对 HookBot 端侧木马能力进行了逆向定性） · 欧洲（德国与波兰金融生态重点关注）及全球；报告测绘共涵盖 160 台主机上的 238 个移动与桌面 RAT 监听端点，其中 HookBot 情报源包含 12 条条目（1 台位于德国 Oracle Cloud 的主机在 2026 年 11 月 13 日被独立实证为活跃 `HOOKBOT PANEL` 面板并列入阻断清单，其余 11 条为 2025 年 7 月至 11 月首次发现的观察名单条目）；本次测绘面向基础设施面板侧，未直接观测受害者手机终端或实际资金损失数值
* **涉事软件与样本**：
  * **恶意家族**：HookBot（衍生自泄漏的 Ermac 与 Hook Android 银行木马代码分支，由 CSIRT KNF 定性为典型端上欺诈 ODF 木马）
  * **实证活跃 C2 面板**：`152.70.24[.]49`，端口 `80` 与 `8443`（托管于德国 Oracle Corporation）；TLS 证书主题 `CN=panel.pecufos[.]com`；JARM 指纹 `1dd40d40d00040d00042d43d000000831b6af40378e2dd35eeac4e9311926e`；8443 端口 HTTP 响应标题 `HOOKBOT PANEL`（含 8 项独立 HookBot 指纹匹配）
  * **其余 11 条历史面板条目（IP 在报告中隐去）**：首次发现时间介于 2025 年 7 月 11 日至 11 月 26 日，分布于 ID（Amazon、Hostinger）、CL（The Constant Company）、DE（2 台 Contabo GmbH 主机，均运行 `CN=TRAEFIK DEFAULT CERT` 且共享完全相同的 JARM `3fd3fd00000000000043d3fd3fd43d79451d8c63b099acafdbabb24551d0e6`，首次发现相隔 18 小时）、US（RouterHosting LLC）、GB（EE Limited 电信网段）、LT（Hostinger 等）及 NL（Ultahost）；其中 5 台呈现 Traefik 反向代理默认证书 `CN=TRAEFIK DEFAULT CERT`
  * **高危权限与关键 API**：`BIND_ACCESSIBILITY_SERVICE`（无障碍服务）、`AccessibilityNodeInfo`（读取界面节点树）、`dispatchGesture`（无障碍手势注入回放）、`MediaProjection`（实时屏幕投影/VNC 推流）、SMS 短信与系统通知访问权限、WebView 悬浮覆盖层权限
  * **同期观测的非关联商品化基础设施参考**：Windows 桌面多端口 RAT 生态（AsyncRAT 121 个监听/55 IP、Quasar 33/30、Remcos 32/30、PureRAT 18/14、DCRat 13/12、RedLine Stealer 5/5、VenomRAT 4/4）与 755 端口开放 HTTP 目录（40 个 Telegram 僵尸网络/DDoS 主题文件，共 14.91 MB、33 个独立 SHA-256，与 HookBot 主机无 IP 或证书关联）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商店外侧载投递与 Android 13–15 受限设置绕过

* **行为序列与强迫交互**：
  1. 依据公开安全披露与 Brandefense 四角色分析模型（Role A: Delivery），攻击者脱离官方应用商店，通过钓鱼诱饵或短信诱导受害者下载仿冒金融或实用工具的恶意 `.apk` 投放器。
  2. 为应对 Android 13 至 Android 15 系统对侧载应用默认封锁无障碍权限的「受限设置」（Restricted Settings）机制，投放器采用基于会话的包安装器（session-based installers）策略绕过限制，诱导受害者最终在系统设置中授予无障碍服务权限。
* **真实诱骗原话 / 界面文案**：原文未披露具体面对受害者屏幕的逐字诱导话术（本研究立足于基础设施与面板侧观测，未捕获受害者手持终端页面）。

![阶段 1 实景（报告原图）：Brandefense 构建的商品化恶意软件即服务三大独立生态与四角色模型（含 Role A 侧载投放与 Role B HookBot 控制面板）](../../../../assets/report_screenshots/p1_perm/brandefense-io-9cd8067e2b_b1f258ee.png)

#### 阶段 2：无障碍节点读取、权限静默自批与 AES-WebSocket 面板报活

* **行为序列与强迫交互**：
  1. 受害者一旦授予 `BIND_ACCESSIBILITY_SERVICE` 权限，HookBot 即借助无障碍 API 读取设备屏幕的 UI 结构树（`AccessibilityNodeInfo`）。
  2. 木马利用无障碍自动点击能力，替用户静默批准 `MediaProjection` 屏幕投影权限及 SMS 短信拦截权限，并主动阻断用户打开「系统设置」或执行卸载操作以维持持久化。
  3. 植入体通过 AES 加密 JSON over WebSocket 信道与远程 `HOOKBOT PANEL` 控制面板（如 `152.70.24[.]49:80/8443`）完成上线报活（Check-in）并接收后续指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：动态 WebView HTML 钓鱼覆盖层与 PIN/助记词/OTP 窃取

* **行为序列与强迫交互**：
  1. HookBot 持续监控手机前台正在运行的应用程序；当受害者打开目标银行或加密货币钱包应用时，控制面板动态向端侧下发 HTML 登录表单代码。
  2. 恶意应用立即在真实银行应用窗口上方绘制 WebView 覆盖层（GUI Input Capture），诱导受害者输入账户登录凭据。
  3. 同时，无障碍服务监听所有文本变更事件，静默记录锁屏 PIN 码、加密货币助记词（seed phrases）及各类用户输入，并同步拦截短信（SMS）与银行推送通知中的一次性验证码（OTP）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（面板动态下发覆盖层）】**
> * 控制面板按目标银行应用动态下发伪造 HTML 登录表单覆盖层，并在真实界面上方弹出诱导受害者输入网银账号密码与一次性验证码。

![阶段 3 实景（报告原图）：CSIRT KNF 逆向与 Brandefense 梳理的 HookBot 从 WebSocket 报活、无障碍自批、WebView 覆盖窃密到 VNC 远程盗刷完整泳道图](../../../../assets/report_screenshots/p1_perm/brandefense-io-9cd8067e2b_c41f58dd.png)

#### 阶段 4：黑屏遮罩掩护下 VNC 实时投屏与 `dispatchGesture` 端上盗刷（ODF）

* **行为序列与强迫交互**：
  1. 当受害者亲自在真实手机银行应用内完成生物识别、口令及多因素认证（MFA）登录并保持有效会话时，HookBot 启动端上欺诈（ODF）接管阶段。
  2. 木马首先在设备屏幕最前端拉起全屏黑色遮罩层（black overlay），彻底遮挡受害者视线，使其无法察觉后台实际操作。
  3. 同步开启 VNC 屏幕实时流将手机显示内容推送至攻击者面板；远端操作员直接在受害者本人手机及已登录的真实网银会话内，调用 Android 无障碍接口 `dispatchGesture` 远程模拟点击与输入动作，完成大额资金转账盗刷，规避服务端设备指纹与短信验证风控。
* **真实诱骗原话 / 界面文案**：原文未披露黑屏遮罩界面上的具体文字说明。

![阶段 4 实景（报告原图）：HookBot 与同期商品化 C2 栈（桌面 .NET RAT 及 Telegram Bot API 生态）协议机制、目标平台与检测信号矩阵](../../../../assets/report_screenshots/p1_perm/brandefense-io-9cd8067e2b_43cf2056.png)

---

### 真实样本静态逆向与代码对抗特征

* **端侧核心能力与通信对抗特征**：
  * **AES 加密载荷屏蔽网络内容检测**：HookBot 植入体与控制面板间的 WebSocket 通信采用 AES 加密 JSON 载荷，导致传统基于明文载荷关键字的网络入侵检测规则失效；防御测绘转而依赖面板侧 HTTP 页面标题、TLS 证书及 JARM 握手指纹进行识别。
  * **关键 Android API 与权限组合**：`BIND_ACCESSIBILITY_SERVICE` + `AccessibilityNodeInfo`（UI 树遍历与权限弹窗自动确认）+ `WebView`（C2 下发动态 HTML 覆盖层）+ `MediaProjection`（屏幕流采集）+ `dispatchGesture`（在已认证网银会话内注入点击流实施 ODF）。
  * **反向代理伪装模板**：历史观测中 5 个早期面板节点运行在 Traefik 反向代理后方，对外暴露默认证书 `CN=TRAEFIK DEFAULT CERT`；两台德国 Contabo VPS 呈现完全一致的 JARM（`3fd3fd00000000000043d3fd3fd43d79451d8c63b099acafdbabb24551d0e6`），符合标准化 Docker 反向代理自动化部署特征。
* **报告发布的确定性检测规则与 MITRE ATT&CK 映射**：
  * **Suricata 规则**：`sid:9515001` 匹配 HTTP 响应中的 `<title>HOOKBOT PANEL</title>`；`sid:9515002` 匹配服务端 TLS 证书主题 `CN=panel.pecufos[.]com`（注：在 TLS 1.3 下服务端证书默认加密，需配合 TLS 解密审计或 JARM 主动探测）。
  * **YARA 规则**：`ODIN_Android_HookBot_Overlay_And_VNC_Dropper` 针对解包后的 Android `classes.dex` 文件及捕获的面板 HTML 页面中的 HookBot 覆盖层与 VNC 投放器特征字符串进行静态匹配。
  * **MITRE ATT&CK Mobile 映射**：`T1417.002`（Input Capture: GUI Input Capture — WebView 覆盖层与 PIN/2FA 捕获）；`T1516`（Input Injection — 无障碍滥用与 VNC 下 `dispatchGesture` 点击回放）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [HookBot Panels, Multi-Port RATs and Telegram Kits - Brandefense ODIN Research](https://brandefense.io/odin-research/reports/hookbot-panels-multi-port-rats-and-telegram-kits)
* [HookBot: Android Banking Trojan Explained and Detected - Brandefense](https://brandefense.io/odin-research/what-is/hookbot)
