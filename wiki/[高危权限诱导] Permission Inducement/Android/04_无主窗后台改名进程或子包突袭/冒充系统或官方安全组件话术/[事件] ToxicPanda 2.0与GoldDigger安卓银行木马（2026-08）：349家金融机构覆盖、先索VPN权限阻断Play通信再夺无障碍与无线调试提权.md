# [事件] ToxicPanda 2.0 与 GoldDigger 安卓银行木马（2026-08）：349 家金融机构覆盖、先索 VPN 权限阻断 Play 通信再夺无障碍与无线调试提权

* **攻击类型**：高危权限诱导 · 移动银行木马与端侧欺诈（ODF）
* **活跃时间与地区**：2026 年 8 月集中披露（Aviatrix 2026-08-20、Broadcom 2026-08-24、Malwarebytes 2026-08） · 全球 16 个国家与地区（`ToxicPanda 2.0` 目标由初代 16 家银行激增至 349 家银行、电子钱包与加密应用，内置 167 条远控指令；同期 `GoldDigger` 在南非与英国发起大规模感染行动）
* **涉事软件与样本**：恶意家族 `ToxicPanda 2.0`（Malwarebytes 检出名 `Android/Trojan.Dropper.agent`、`Android/Trojan.FakeApp.ACR2401245FC11`；Symantec 检出名 `AdLibrary:Generisk`、`Android.Reputation.2`、`AppRisk:Generisk`）与 `GoldDigger`；伪装系统更新、系统组件、安全工具、文档查看器、银行助手以及航空公司与零售购物应用；分发载体为 Amazon AWS 云存储桶与第三方替代应用商店；涉高危权限含本地 `VPN`、无障碍服务（`Accessibility Service`）、设备管理器（`Device Administrator`）、应用悬浮窗（`Overlay`）、开发者选项与无线调试（`Wireless Debugging` / ADB）及电池优化白名单

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：云存储桶侧载与伪装应用引流

* **行为序列与强迫交互**：
  1. **ToxicPanda 2.0 分发链路**：攻击者利用未请求消息、恶意广告或冒充技术支持沟通，诱导用户脱离 Google Play 官方渠道，直接从 Amazon AWS 托管存储桶侧载安装伪装为系统更新、安全工具、文档查看器或银行助手的释放器（Dropper）。
  2. **GoldDigger 并发活动**：在南非与英国地区，攻击者通过 AWS 存储桶与替代应用商店分发高仿航空公司与零售购物应用的恶意安装包，吸引消费者侧载安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：假安装进度流先骗本地 VPN 权限以阻断 Play 通信

* **行为序列与强迫交互**：
  1. 受害者启动侧载的 ToxicPanda 2.0 释放器后，程序立即呈现高仿真“假安装流程”界面，制造正在初始化或配置安装环境的假象。
  2. 释放器抢先弹出系统 VPN 授权请求，诱导用户批准创建本地 VPN 配置文件。
  3. 获得 VPN 权限后，木马定向阻断设备与 Google Play 及 Google Play Services 之间的网络通信，干扰云端查杀与安全校验，为后续核心载荷落地制造“断网屏蔽”窗口。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 释放器在启动后展示虚假安装流程界面，以推进应用安装与环境配置为由，优先诱导受害者批准本地 VPN 权限。

#### 阶段 3：解密释放载荷、夺取无障碍与自动化无线调试提权

* **行为序列与强迫交互**：
  1. 在屏蔽 Google Play 通信后，释放器从自身包内解密并提取隐藏核心载荷，随后引导受害者完成二次安装并授予 Android 无障碍服务权限；部分变体同步索取设备管理器权限以锁死卸载入口。
  2. 获得无障碍控制权后，ToxicPanda 2.0 自动化绕过主流安卓厂商（OEM）的后台电池优化策略以维持持久化驻留，并尝试自动操控系统设置开启开发者选项与无线调试（ADB）配对以获取更高执行权限。
  3. 后台提权与篡改配置期间，木马在屏幕顶层覆盖伪造的 `"system update"` 遮罩界面，遮蔽自动化操作痕迹并阻止用户干预。
* **真实诱骗原话 / 界面文案**：

> **【伪装系统更新遮罩界面】**
> * `"system update"`（系统更新）

#### 阶段 4：覆盖层窃密与端侧实时欺诈（ODF）

* **行为序列与强迫交互**：
  1. ToxicPanda 2.0 借助无障碍服务持续读取屏幕 UI 元素与前台应用状态，针对全球 16 国 349 家银行、电子钱包及加密货币应用动态下发恶意 HTML 钓鱼覆盖层，同时捕获银行 PIN 码、登录凭据与设备锁屏密码。
  2. 攻击者通过 HTTPS 之上的持久化 WebSocket 通道下发 167 条远控指令，并结合 RTMP 实时画面回传控制受感染终端；GoldDigger 亦利用实时控屏、短信拦截与覆盖层窃密实施自动化交易篡改。
  3. 运营者直接在受害者本机已登录的银行会话内完成转账盗刷（端侧欺诈 ODF），完整继承受害者可信设备指纹、本机 IP 与历史行为上下文，从而规避银行后端基于陌生设备或异常地域的反欺诈拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **两阶段加密释放与流量屏蔽架构**：Dropper 将真正的核心恶意载荷加密封装于应用内部，待骗取本地 `VPN` 权限并定向切断 Google Play / Play Services 通信后再行动态解密与安装，降低静态签名与云端在线查杀命中率。
* **无障碍驱动的高权扩展**：以 Android 无障碍服务为枢纽，联动 `Device Administrator` 防卸载控制、跨 OEM 厂商的电池优化豁免自动化以及针对 Android 无线调试（ADB）的自动配对提权逻辑，实现接近完全接管设备的持久化控制。
* **实时双工远控与覆盖层体系**：通过 HTTPS 升级至持久化 WebSocket 建立 C2 双向控制通道（支持 167 条远控指令），配合 RTMP 画面流回传及针对 349 家金融目标的 HTML 凭据覆盖层、PIN 捕获与锁屏口令窃取机制支撑端侧欺诈。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ToxicPanda 2.0 can take over your Android phone and banking apps - Malwarebytes](https://www.malwarebytes.com/blog/mobile/2026/08/toxicpanda-2-0-can-take-over-your-android-phone-and-banking-apps)
  * [ToxicPanda 2.0 Refines Overlay Attacks and Abuse of Accessibility Services - Broadcom](https://www.broadcom.com/support/security-center/protection-bulletin/toxicpanda-2-0-refines-overlay-attacks-and-abuse-of-accessibility-services)
  * [ToxicPanda 2.0 & GoldDigger: Advanced Android Banking Malware Analysis 2026 - Aviatrix](https://aviatrix.ai/threat-research-center/toxicpanda-20-golddigger-android-banking-attacks-2026)
