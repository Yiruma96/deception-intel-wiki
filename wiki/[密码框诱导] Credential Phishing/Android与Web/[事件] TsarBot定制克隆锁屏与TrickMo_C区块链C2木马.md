# [事件] TsarBot定制克隆锁屏与TrickMo_C区块链C2木马

* **攻击类型**：设备端金融欺诈与银行木马（On-Device Fraud / 无障碍服务滥用 / 定制伪造锁屏凭据窃取 / WebView 覆盖层钓鱼 / 去中心化区块链 C2 与移动端代理跳板）
* **活跃时间与地区**：2019年9月起演进至 2025年–2026年9月（TrickMo.C 变种发现于 2026年1月–2月；TsarBot 由 Cyble 于 2025年初披露） · 欧洲（法国、意大利、奥地利、西班牙、德国）及全球 90 个国家和地区（Android 平台） · **定量指标**：
  * **全局移动银行威胁态势（Zimperium 2026 报告）**：2025 年全年共追踪 34 个活跃恶意软件家族，针对全球 90 个国家的 1,243 家金融机构（美国受针对应用达 162 款，较 2023 年的 109 款明显上升）；Android 恶意软件驱动的欺诈交易量同比增长 67%；`TsarBot`、`CopyBara` 与 `Hook` 三大家族合计覆盖分析样本中超过 60% 的全球银行与金融科技应用，且近半数家族已具备加密设备文件的勒索敲诈能力。
  * **TsarBot 家族波及范围**：全球针对超过 750 款银行、金融、加密货币、支付、电商及社交媒体应用。
  * **TrickMo 历史与 TrickMo.C 规模**：2024 年 Zimperium 识别 40 个不同 TrickMo 样本，同年 Cleafy Labs 披露其配置错误的 C2 服务器泄露了来自超过 13,000 台被控设备的 12 GB 受害者凭据与个人文档数据；2026 年 1–2 月发现的 `TrickMo.C` 集中针对法国、意大利和奥地利的银行、金融科技、加密钱包及身份验证器用户。
* **涉事软件与样本**：
  * **TsarBot（`apk.tsarbot`）**：伪装为 `Google Play Services` 的投放器（Dropper），利用多端口 WebSocket C2 通信，针对全球 750 余款金融、加密与电商应用；关联同生态端侧欺诈家族 `CopyBara`（2023 年底起在意大利和西班牙针对银行与加密交易所）与 `Hook`（源自 2023 年 `ERMAC` 演进，通过 GitHub 仓库与钓鱼网站传播）。
  * **TrickMo.C（2026 变种）**：采用畸形 ZIP（malformed ZIP）与 `JSONPacker` 混淆逃避静态分析的侧载投放器、运行时动态加载的 APK 模块、内嵌原生 TON（The Open Network）回环代理（解析 `.adnl` 伪顶级域名，出站走 UDP 51400 等端口）、SSH 隧道与 SOCKS5 代理模块、预置未激活的完整 NFC 权限与 `Pine` 运行时 Hook 框架；高危权限含 Android `Accessibility Services`（无障碍服务）、`Install Unknown Apps`（未知来源安装）、全量 NFC 权限与短信/通知拦截能力。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒金融钓鱼站与社工“安全核验”引流

* **行为序列与强迫交互**：
  1. **钓鱼网站与 GitHub 仓库投递**：`TsarBot` 通过高度仿冒正规金融机构平台的钓鱼网站分发，诱导受害者离开官方应用商店；同系列高危家族 `Hook` 亦被观测到借助 GitHub 仓库与钓鱼站双线传播。
  2. **电话社工假冒银行“安全核验”（端侧欺诈典型引流）**：Guardsquare 披露的实战案例中，受害者接到自称来自开户银行的“银行员工（bank employee）”来电，对方在电话中引导受害者配合完成所谓的“安全检查（security check）”，并促使其安装一个看似“银行应用更新”的安装包。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 电话社工话术：施害者冒充银行工作人员（`"bank employee"`），引导受害者配合执行所谓“安全检查（`"security check"`）”，并诱使安装伪装为银行客户端更新的恶意软件。

#### 阶段 2：伪装系统组件侧载与逃避静态检测

* **行为序列与强迫交互**：
  1. **TsarBot 伪装 Google Play Services 安装**：受害者从仿冒金融页面下载安装包后，落地的是伪装为 `Google Play Services` 的投放器（Dropper），借助系统核心服务名称降低用户对“安装未知应用（Install Unknown Apps）”风险提示的戒心并完成侧载。
  2. **TrickMo.C 畸形 ZIP 与运行时动态拉取**：`TrickMo.C` 投放器利用畸形 ZIP 文件结构与 `JSONPacker` 混淆逃避静态查杀与商店扫描；启动后直接激活内嵌的原生 **TON 区块链代理**（监听本地回环端口），将宿主 APK 内所有 HTTP 客户端的 C2 请求封装并路由至 `.adnl` 节点地址（经由 UDP 51400 等端口接入 TON 点对点覆盖网络），彻底绕开公共 DNS 与 IP 黑名单封锁，再从远端静默拉取运行时 APK 功能模块。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `TsarBot` 投放器在安装包名称与图标上伪装为系统关键组件 `Google Play Services` 诱导用户放行安装。

#### 阶段 3：无障碍诱导授权、1:1 定制克隆锁屏与覆盖层窃密

* **行为序列与强迫交互**：
  1. **夺取无障碍服务（Accessibility Services）**：木马诱导受害者授予 Android 无障碍服务权限，由此获得屏幕内容读取、模拟点击滑动、键盘记录以及静默拦截/清除通知的高危控制权。
  2. **TsarBot 按本机解锁方式 1:1 定制假锁屏**：不同于粗糙的通用弹窗，`TsarBot` 在端内探测受害者设备当前实际配置的锁屏类型（数字 PIN 码或九宫格手势图案），随即动态构建外观完全吻合的**定制伪造锁屏界面（fake lock screen）**覆盖在屏幕上，静默捕获并记录受害者输入的真实设备解锁凭据。
  3. **WebView 覆盖层钓鱼与 OTP 静默压制**：当受害者打开 750 余款目标银行、加密钱包、支付或验证器应用时，`TsarBot` 与 `TrickMo.C` 在真实应用上方叠加透明或高仿的 HTML / WebView 登录覆盖页（overlay），诱骗输入银行登录账密与信用卡信息；同时利用无障碍服务与短信拦截能力，在后台静默捕获并清除一次性验证码（OTP）短信及通知栏提醒，全程不向机主显示任何异常提示。
* **真实诱骗原话 / 界面文案**：原文未披露覆写登录页及定制假锁屏内的逐字界面字符串。

#### 阶段 4：黑屏遮罩真机盗转、网络跳板代理与勒索扩张

* **行为序列与强迫交互**：
  1. **黑屏遮罩掩护真机实时欺诈（On-Device Fraud）**：由于攻击者已同时掌握设备解锁凭据（PIN/图案）与银行凭据，`TsarBot` 与 `TrickMo.C` 通过实时屏幕流（screen streaming）和双向远程控制直接接管受害者手机，拉起**纯黑覆盖遮罩（black overlay screen）**遮挡受害者视线，在后台模拟点击、滑动与输入，直接在受害者本机已认证的真实银行 App 会话内发起即时转账；正如 Guardsquare 案例所述，受害者完成安装仅 20 分钟后账户余额即被转空，而由于交易源自客户常用真实设备、家庭网络 IP 与已登录会话，银行服务端风控几乎无法察觉异常。
  2. **TrickMo.C 将手机转为内网探测与 SOCKS5 代理跳板**：最新运行时加载模块为攻击者新增 **SSH 隧道**、**SOCKS5 代理**及 5 条网络侦察命令（`curl`、DNS 查询、`ping`、`telnet`、`traceroute`）。当受感染手机接入企业 Wi-Fi 或内部 VPN 时，攻击者可直接以手机为内网跳板探测企业内部资源，或借由手机真实的住宅/企业出口 IP 发起金融交易以绕过银行基于 IP 信誉与地理位置的风控策略。
  3. **预置能力与勒索威胁**：`TrickMo.C` 宿主 APK 已预置但暂未激活完整的 **NFC 权限**及 **`Pine` 运行时 Hook 框架**，后续无需更新 APK 即可通过 C2 下发模块启用近场支付（NFC tap-to-pay）中继或 Hook 其他应用网络/认证 SDK；同时 Zimperium 2026 年报指出，近半数活跃移动银行木马家族已集成文件加密勒索能力，可在窃密之后进一步敲诈受害者。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方文字话术。

---

### 真实样本静态逆向与代码对抗特征

* **TsarBot（`apk.tsarbot`）端侧对抗与通信特征**：
  * 覆盖全球 750+ 银行/金融/加密/电商目标应用列表，通过 WebSocket 在多个端口上与 C2 维持双向通信，接收指令并动态执行端内欺诈（模拟 `swipe`/`tap`/输入凭据）。
  * 结合设备锁屏状态探测动态生成匹配 PIN 或手势图案的伪造锁屏采集器，并在执行自动操作时启用 `black overlay screen` 隐藏屏幕交互轨迹。
* **TrickMo.C 静态逃避、TON `.adnl` 路由与运行时扩展特征**：
  * **静态免杀与动态加载**：Dropper 采用畸形 ZIP（malformed ZIP）与 `JSONPacker` 混淆包裹载荷，规避应用商店及传统签名查杀；核心扩展功能通过运行时动态加载 APK 模块（runtime-loaded APK）下发。
  * **去中心化 TON 覆盖网络 C2**：宿主 APK 内嵌原生 TON 代理并绑定本地回环端口，HTTP 客户端所有 C2 请求均指向 base32 编码的 `.adnl`（Abstract Datagram Network Layer）地址，出站连接表现为发往 TON 节点的 UDP 51400 端口加密流量或 TON API HTTPS 请求，在网络特征上与正常 Telegram TON 流量高度混同，彻底免疫传统域名查封与 IP 封禁。
  * **内网侦察与代理原语**：运行时模块开放 5 项网络探测命令（`curl`、DNS lookup、`ping`、`telnet`、`traceroute`）以及 SSH 隧道与 SOCKS5 出口代理。
  * **静默预置（Reserved）高危组件**：APK 清单已声明完整 NFC 权限并在代码中打包 `Pine` 运行时 Hook 框架，当前均处于未激活状态，等待 C2 下发指令后在不更换宿主机 APK 的前提下解锁 NFC 刷卡中继或跨应用 SDK 劫持。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Zimperium: New 2026 Report Finds TsarBot, CopyBara, and Hook Target 60%+ Global Banking Apps (2026-03-19)](https://zimperium.com/resources/new-zimperium-report-finds-banking-malware-expands-global-reach-targeting-1200-financial-apps)
  * [Malpedia: TsarBot (`apk.tsarbot`) Technical Overview & Cyble Reference (2025-03-28)](https://malpedia.caad.fkie.fraunhofer.de/details/apk.tsarbot)
  * [Guardsquare: On-Device Fraud and Mobile Malware — TsarBot, CopyBara & Hook (2026-09-29)](https://www.guardsquare.com/blog/on-device-fraud-mobile-malware)
  * [The Hacker News: New TrickMo.C Variant Uses TON Blockchain C2 and SOCKS5 Proxies (2026-05-12)](https://thehackernews.com/2026/05/new-trickmo-variant-uses-ton-c2-and.html)
  * [Cloud Security Alliance: TrickMo Goes Dark — TON Blockchain C2 Research Note (2026-05-12)](https://labs.cloudsecurityalliance.org/wp-content/uploads/2026/05/CSA_research_note_trickmo-blockchain-c2-ai-detection-evasion_20260512-csa-styled.pdf)
