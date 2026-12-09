# [事件] Drinik伪装印度所得税退税应用诱导无障碍与MediaProjection实时录屏窃取生物识别PIN与网银案

* **攻击类型**：假冒政务退税应用诱导与无障碍/`MediaProjection` 录屏盗刷（仿冒印度税务部门 + 真实官网 WebView 劫持 + 生物识别回退 PIN 与网银录屏窃取 + `CallScreeningService` 拒接来电）
* **活跃时间与地区**：2016 年首次作为短信窃密木马现身；2021 年 8–9 月演化为银行木马（CERT-In 于 2021 年 9 月发布预警，Cyble 于 2021 年 9 月披露 v1 变种）；2022 年 2 月与 8 月相继出现 v2/v3 变种，2022 年 10 月 18 日捕获最新 `iAssist.apk` 样本（Cyble 报告发布于 2022 年 10 月 27 日） · 印度 · 2021 年 CERT-In 警示约 **27 家**印度银行客户受威胁，2022 年 10 月变种在 APK 内硬编码明确针对 **18 家**印度主流银行
* **涉事软件与样本**：伪装应用名称：`iAssist`（`iAssist.apk`），早期同 C2 关联样本名含 `iApp.apk`、`teamapp.apk`；包名：`lincoln.auy.iAssist`；SHA-256：`86acaac2a95d0b7ebf60e56bca3ce400ef2f9080dbc463d6b408314c265cb523`（SHA-1：`ba2fb55bb89c98aec3a2130b22584d8c299451ba`，MD5：`0c6257e385f33e46c1839f59bc4b53d7`）；恶意家族：`Drinik`（MITRE ATT&CK 软件编号 `S1054`）；C2 与钓鱼基础设施：`hxxp://gia[.]3utilities.com`（解析 IP：`198[.]12.107[.]13`，含 `http://198.12.107.13/iaserver.php`）、`hxxp://gia.3utilities[.]com/Refund/redir.php?i=RefundApproved&source=App&uid=`、假退税钓鱼站点 `hxxp://192.227.196[.]185/1305275237/uv4h.php?...`；高危权限：`AccessibilityService`、`MediaProjection`、`CallScreeningService`、`RECEIVE_SMS`、`READ_SMS`、`SEND_SMS`、`READ_CALL_LOG`、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒印度所得税退税通知诱使侧载安装

* **行为序列与强迫交互**：
  1. 攻击者假借印度所得税部门（Income Tax Department of India）名义，通过包含钓鱼链接的短信或外部渠道诱导纳税人下载并侧载安装名为 `iAssist.apk`（`lincoln.auy.iAssist`）的伪装应用。
  2. 该变种延续了 2021 年 9 月以来针对印度纳税人退税主题的社会工程学诱饵设计，并在安装包内明确配置了 18 家目标印度银行关键词列表。
* **真实诱骗原话 / 界面文案**：原文未披露引流短信的逐字原文。

#### 阶段 2：诱导开启无障碍服务并自动接管 Play Protect 与屏幕录制授权

* **行为序列与强迫交互**：
  1. `iAssist` 首次启动后，先向受害者申请短信、通话记录与存储等常规敏感权限，随即弹出界面强制引导用户前往系统设置开启 `AccessibilityService`（无障碍服务）。
  2. 一旦获得无障碍服务权限，木马立即利用自动化手势（auto-gestures）替用户自动确认并获取 `MediaProjection` 屏幕录制权限、尝试关闭 Google Play Protect 防护，并激活按键记录功能。
* **真实诱骗原话 / 界面文案**：原文未披露无障碍引导页的具体文字，仅见权限弹窗界面与后续登录拦截提示。

#### 阶段 3：前置生物识别 PIN 窃取、真实税务门户代理登录与虚假高额退税弹窗

* **行为序列与强迫交互**：
  1. 与 2021 年 9 月版（纯静态仿冒登录页）及 2022 年 2 月版（仿冒页叠加录屏）不同，2022 年 8–10 月最新版在进入税务页之前，先弹出一个伪造的**生物识别验证屏幕**；当受害者输入设备解锁/生物识别回退 PIN 码时，木马同步通过 `MediaProjection` 录屏与按键记录窃取该 PIN 并上传至 C2。
  2. 验证通过后，木马直接在内置 `WebView` 中加载**真实的印度所得税官网** `hxxps://eportal[.]incometax.gov.in`；当受害者输入 PAN/Aadhaar 等有效 User ID 时，木马立刻启动 `MediaProjection` 实时录屏并将视频回传 C2。
  3. 网页加载完成后，`onPageFinished()` 方法持续校验当前 URL：若停留在 `#/login` 或通过 `getLogingStat` 判定为未登录新用户，则弹出提示要求用户先登录真实税务账号；一旦检测到登录成功并跳转至仪表盘 `hxxps://eportal.incometax[.]gov.in/iec/foservices/#/dashboard`，木马立即在真官网之上弹出伪造对话框，谎称系统核算其享有 `Rs.57,100` 即时退税。
* **真实诱骗原话 / 界面文案**：

> **【未登录状态诱导登录提示原文】**
> * `"To use this functionality, you are required to log in first!"`（要使用此功能，您需要先登录！）
>
> **【登录真官网后弹出的伪造高额退税对话框原文】**
> * `"Our database indicates that you are eligible for an instant tax refund of Rs.57,100.\ – from your previous tax miscalculations till date. Click Apply to apply for instant refund and receive your refund in your registered bank account in minutes."`（我们的数据库显示，根据您迄今为止以往的税款计算误差，您有资格获得 57,100 卢比的即时退税。点击“申请”即可申请即时退税，并在几分钟内将退税款转入您的注册银行账户。）
>
> **【退税钓鱼页按钮与历史版本登录页文案】**
> * `"Apply"`（申请） / `"Proceed to the verification steps"`（继续验证步骤）
> * 2022 年 2 月版伪装界面：`"Income Tax Refund Portal"` / `"Login with your PAN and registered mobile number"` / `"100% SECURE"`

![阶段 3 实景（报告原图）：Drinik 三个版本登录界面演进对比（2021年9月假页 → 2022年2月假页+右上角录屏图标 → 2022年8月加载真实税务官网+右上角录屏图标）](../../../../assets/report_screenshots/p1_perm/cyble-com-d2a5ff87b5_0c59803c.png)

#### 阶段 4：诱导跳转网银核验、全量个人/银行卡窃取与阻断来电防干预

* **行为序列与强迫交互**：
  1. 受害者点击虚假对话框中的 `"Apply"` 后，应用跳转至 C2 重定向链接 `hxxp://gia.3utilities[.]com/Refund/redir.php?i=RefundApproved&source=App&uid=`，继而转入托管于 `192.227.196[.]185` 的高仿所得税退税钓鱼页。
  2. 点击 `"Proceed to the verification steps"` 后，页面依次索取全名、Aadhaar 号、PAN 税号等身份信息，以及银行账号、信用卡号、CVV 与卡密码（PIN），随后展示汇总确认页，并进一步要求受害者输入**网上银行登录凭据（Net Banking credentials）**以“核验 ITR 退税详情”。
  3. 与此同时，当用户打开清单中 18 家目标印度银行相关界面触发无障碍事件、且来源匹配 SharedPreferences 键 `"newCLICKJACK"` 中的银行关键词时，木马即刻记录击键凭据；同时利用清单中注册的 `CallScreeningService` 静默拒接来电并将来电状态上报 C2，防止银行风控或反诈回访电话打断盗刷。
  4. 恶意程序还通过 Firebase Cloud Messaging（FCM）接收 `processCMD` 远程指令，执行隐藏应用图标（`DISABLE_ICON`）、静音通话与通知（`KILLSOUND`）等持续隐匿操作。
* **真实诱骗原话 / 界面文案**：原文未提供本阶段钓鱼表单页内的完整提示段，仅在页面流程中以“Proceed to the verification steps”与“使用网银凭据核验 ITR 退税详情”诱导输入敏感金融信息。

![阶段 4 实景（报告原图）：Drinik 控制端 IP（198.12.107.13）与历史关联样本（iApp.apk、teamapp.apk）溯源截图](../../../../assets/report_screenshots/p1_perm/cyble-com-d2a5ff87b5_6da5919e.png)

---

### 真实样本静态逆向与代码对抗特征

* **字符串动态解密与组件声明**：样本对内部敏感字符串实施加密混淆，运行时调用自定义解密逻辑还原；清单文件声明 `RECEIVE_SMS`、`READ_SMS`、`SEND_SMS`、`READ_CALL_LOG` 及外部存储读写权限，并注册 `CallScreeningService` 用于静默拦截/拒接来电。
* **真假页面协同状态机（`onPageFinished()` 与 `getLogingStat`）**：核心 `WebView` 监听页面加载完成回调，精准比对真官网 URL `.../iec/foservices/#/login` 与 `.../iec/foservices/#/dashboard` 判断真实登录态；仅在确认受害者拥有真实税务账号并完成登录后才触发本地退税诱饵弹窗与外跳钓鱼页，过滤无效扫描与未登录会话。
* **银行关键词触发击键窃密与 FCM 远控指令集**：无障碍服务依据 SharedPreferences 键 `newCLICKJACK` 内置的 18 家印度银行关键词匹配窗口事件实施定向击键采集；同时借助 `FirebaseCloudMessaging` 解析 `processCMD` 指令（含 `VERIFYMOBILE`、`OPENAPPCOMPONENT`、`GETAUTOCMD`、`DISABLE_ICON`、`KILLSOUND`、`CHECKOVERLAY`、`DEFOREGROUNDIFY`），配合 `MediaProjection` 录屏实现跨应用全流程凭据窃取。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Drinik Malware Returns Impersonating Indian Income Tax Dept via Screen Recording & Keylogging - Cyble](https://cyble.com/blog/drinik-malware-returns-with-advanced-capabilities-targeting-indian-taxpayers)
  * [MITRE ATT&CK Mobile T1513: Drinik MediaProjection Screen Recording](https://attack.mitre.org/techniques/T1513)
