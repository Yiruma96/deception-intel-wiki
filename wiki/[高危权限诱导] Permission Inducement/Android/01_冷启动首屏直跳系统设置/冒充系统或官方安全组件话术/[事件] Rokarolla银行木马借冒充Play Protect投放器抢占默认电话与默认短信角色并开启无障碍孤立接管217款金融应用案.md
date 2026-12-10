# [事件] Rokarolla银行木马借冒充Play Protect投放器抢占默认电话与默认短信角色并开启无障碍孤立接管217款金融应用案

* **攻击类型**：Android 全功能银行木马 · 两阶段安全组件伪装投放、高危权限诱导与受害者通信孤立（Victim Isolation）
* **活跃时间与地区**：2026 年 6 月公开披露 · 面向全球 Android 金融用户 · 定向覆盖 **217 款**银行与加密货币应用，内置 **137 条**远控指令
* **涉事软件与样本**：
  * **恶意家族**：`Rokarolla`（以其 C2 基础设施命名），采用两阶段投放结构并结合混淆及 `JSONPacker` 加壳逃避静态检测。
  * **伪装载体与分发站点**：仿冒 `TikTok`（实景诱饵显示为 `TikTok 18+`）或 `Google Chrome` 的钓鱼下载站（如 `hxxps[://]infocontablidades[.]it[.]com/`）；首阶段投放器高仿 `Google Play Protect`（亦见冒充 `Google Play Update` 形态）。
  * **C2 基础设施与高危权限**：基于 HTTPS 通信并支持远端动态下发备用域名（示例：`beralisvc[.]info`、`blestorians[.]cfd`、`abiorime[.]cfd`、`morevoms[.]cfd`）；集中索取安装未知应用、Android 无障碍服务、通知读取、后台常驻、短信读写以及系统**默认电话处理程序**与**默认短信处理程序**角色。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：热门应用仿冒引流与高仿 Play Protect 安全核验

* **行为序列与强迫交互**：
  1. 受害者访问伪装成 `TikTok` 或 `Google Chrome` 的恶意站点（如 `infocontablidades[.]it[.]com`），下载首阶段投放器（Dropper）。
  2. 首阶段投放器运行后呈现高仿 `Google Play Protect` 安全扫描页面，以绿色对勾展示“病毒扫描”“仿冒应用检查”“其他风险”全部通过的虚假结论，借谷歌官方安全背书诱导受害者点击安装 `TikTok 18+`。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Google Play Protect 扫描页面原话】**
> * `"Play Protect"` / `"No harmful apps found"` / `"Play Protect scanned moments ago"`（“Play 保护机制 / 未发现有害应用 / Play 保护机制刚刚完成扫描”）
> * `"Virus scan: No viruses found"`（“病毒扫描：未发现病毒”）
> * `"Counterfeit app check: App is legitimate"`（“仿冒应用检查：应用合法”）
> * `"Other risks: No other risks found"`（“其他风险：未发现其他风险”）
> * `"Play Protect regularly checks your apps and device for harmful behaviour."`（“Play 保护机制会定期检查您的应用和设备是否存在有害行为。”）

#### 阶段 2：拆解未知来源限制并释放二阶段核心载荷

* **行为序列与强迫交互**：
  1. 受害者点击绿色 `Install` 按钮后，投放器自动跳转至 Android 系统 `Install unknown apps` 设置页，引导为 `TikTok 18+` 开启 `Allow from this source` 开关。
  2. 随即拉起系统安装确认窗释放并安装二阶段 `Rokarolla` 核心银行木马，绕过 Android 对单阶段侧载应用的受限设置约束。
  3. 安装与初始化期间，木马还会弹出全屏“正在安装更新”虚假进度遮罩，阻断正常屏幕交互以掩盖后台动作。
* **真实诱骗原话 / 界面文案**：

> **【二阶段侧载授权界面原话】**
> * `"Install unknown apps"` / `"TikTok 18+"` / `"Allow from this source"`（“安装未知应用 / TikTok 18+ / 允许来自此来源的应用”）
> * `"Do you want to install this app?"`（“要安装此应用吗？”）

![阶段 2 实景（报告原图）：首阶段投放器高仿 Google Play Protect 安全核验页，并串联引导开启未知来源安装以释放二阶段载荷](../../../../assets/report_screenshots/p1_perm/zimperium-com-4a75427984_a8dafbe3.png)

#### 阶段 3：年龄合规托词与箭头图解诱开无障碍及全套通信权限

* **行为序列与强迫交互**：
  1. 二阶段 `Rokarolla` 启动后，首先展示带 `66% Verification` 进度条的虚假 `Content Access` 界面，借口“遵守当地法规需验证 18+ 年龄状态以解除系统内容限制”，诱导用户继续配置。
  2. 紧接着展示带箭头标识的图文引导页，逐步指引受害者进入系统“无障碍”列表选中 `TikTok`，在系统高危警告对话框中点击 `Allow` 授予完全控制权。
  3. 随后连续弹出短信收发、允许后台常驻运行与通知读取权限申请，并进一步诱导将自身设为系统**默认短信处理程序**与**默认电话处理程序**。
* **真实诱骗原话 / 界面文案**：

> **【虚假年龄验证与内容解锁界面原话】**
> * `"Content Access"` / `"Waiting for confirmation"` / `"Please complete the verification to access restricted content."`（“内容访问 / 等待确认 / 请完成验证以访问受限内容。”）
> * `"To comply with local regulations and safety standards, this device requires a verified age status. This system service ensures that adult content is only accessible to users over 18. This action removes system restrictions on displaying 18+ category materials. Please confirm your agreement with the nature of the content to complete the setup."`（“为遵守当地法规与安全标准，本设备需要验证年龄状态。该系统服务确保成人内容仅向 18 岁以上用户开放。此操作将解除系统对显示 18+ 类别内容的限制。请确认您同意该内容性质以完成设置。”）
>
> **【无障碍图文引导与权限确认原话】**
> * `"To complete setup / follow the instruction"` / `"Remember all the steps of this instruction marked with arrows."`（“为完成设置，请按说明操作 / 请记住本说明中带有箭头标记的所有步骤。”）
> * `"Allow TikTok to have full control of your device?"`（“允许 TikTok 完全控制您的设备吗？”）
> * `"Allow TikTok to send and view SMS messages?"` / `"Let app always run in background?"` / `"Allow notification access"`（“允许 TikTok 发送和查看短信吗？ / 允许应用始终在后台运行吗？ / 允许通知访问权限”）

![阶段 3 实景（报告原图）：木马以 18+ 年龄合规验证为托词，通过箭头图解手把手诱导开启 Android 无障碍完全控制权限](../../../../assets/report_screenshots/p1_perm/zimperium-com-4a75427984_49b2bc22.png)

![阶段 3 实景（报告原图）：木马连续引导授予短信读写、后台常驻运行与通知读取权限](../../../../assets/report_screenshots/p1_perm/zimperium-com-4a75427984_c887e6d0.png)

#### 阶段 4：受害者通信孤立与系统防护削弱

* **行为序列与强迫交互**：
  1. 从应用抽屉隐藏自身图标，并依托无障碍操作尝试主动停用真实的 Google Play Protect 安全机制。
  2. 静默关闭设备全部音量与振动提示，同时强制保持屏幕常亮，避免熄屏锁机中断后台自动操控与钓鱼覆盖层。
  3. 凭借默认电话与默认短信处理程序身份，直接阻断银行呼入的风控核实电话并吞没全部欺诈预警短信与一次性验证码，使受害者在资金被盗期间与发卡行完全失联。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 5：凭据收割、动态覆盖层钓鱼与剪贴板篡改

* **行为序列与强迫交互**：
  1. 渲染高仿 Android 原生界面的假锁屏覆盖层，捕获设备 PIN 码、手势图案或密码，以便后续在锁屏状态下远程接管。
  2. 上报已安装应用清单并从 C2 拉取针对 217 款金融与加密货币应用的注入配置；命中激活目标（如 Imagin 银行）时将远端 HTML 钓鱼页缓存至本地 SQLite，并在用户打开真实应用时即时弹出假登录页窃取账号与银行卡数据。
  3. 启动全局按键记录、屏幕文本采集与 WhatsApp 联系人定向抓取（通过识别界面常见关键词提取联系人信息）；同步利用定时截屏上传（Pseudo-VNC）监视屏幕画面，并静默篡改剪贴板替换加密货币收款钱包地址。
* **真实诱骗原话 / 界面文案**：原文未披露银行覆盖层钓鱼页具体文字。

---


![阶段 2 实景（报告原图）：Rokarolla 仿冒 TikTok 以 18+ 内容访问验证为由引导开启无障碍服务的三步实机界面](../../../../assets/report_screenshots/p1_perm/www-helpnetsecurity-com-993a4d790c_689b779d.png)

![阶段 4 实景（报告原图）：Rokarolla 上报已安装应用包名至 C2 并接收 Base64 HTML 渲染 Imagin 银行伪造登录覆盖层全流程](../../../../assets/report_screenshots/p1_perm/www-helpnetsecurity-com-993a4d790c_db3c60b8.png)

### 真实样本静态逆向与代码对抗特征

* **核心攻击面与战术归纳**：整体架构围绕三大高阶能力展开——初始伪装与加壳投递（两阶段 Dropper 绕过侧载受限设置 + `JSONPacker` 混淆加壳）、高危特权与通信接管（无障碍 UI 节点解析与输入注入 + 默认短信/电话角色垄断）、防御规避与受害者孤立（静音消震、强制常亮、停用 Play Protect 及多覆盖层遮蔽）。
* **动态配置与低噪监控机制**：首次回连上报基础硬件与系统画像以分配唯一 `botId`，随后经由配置下发接口动态轮换备用 C2 域名并按包名按需拉取钓鱼 HTML 载荷；屏幕监控弃用易触发系统提示的连续投屏 API（MediaProjection），改为周期性 PNG 快照抓取并在每次上传后重置清理状态（Pseudo-VNC），提升潜伏隐蔽性。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Rokarolla: Android Banker Targeting 217 Apps with Play Protect Dropper & Complete Device Takeover - Zimperium](https://zimperium.com/blog/rokarolla-android-banker-with-complete-device-takeover-capabilities)
  * [Rokarolla Trojan Combines Banking Fraud With Victim Isolation via Default Call and Text Handler - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/rokarolla-android-banking-trojan)
* [Rokarolla Android trojan targets banking and crypto users, enables device takeover - Help Net Security](https://www.helpnetsecurity.com/2026/06/17/rokarolla-android-banking-trojan-device-takeover)
* [Rokarolla Android Trojan: Full Device Control and Persistence - Aviatrix](https://aviatrix.ai/threat-research-center/rokarolla-android-trojan-2026)
