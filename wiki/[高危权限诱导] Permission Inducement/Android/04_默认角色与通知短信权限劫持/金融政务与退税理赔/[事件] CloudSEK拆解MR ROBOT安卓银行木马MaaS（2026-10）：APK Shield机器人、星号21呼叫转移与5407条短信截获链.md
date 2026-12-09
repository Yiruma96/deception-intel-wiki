# [事件] CloudSEK拆解MR ROBOT安卓银行木马MaaS（2026-10）：APK Shield机器人、星号21呼叫转移与5407条短信截获链

* **攻击类型**：Android 商业化银行木马恶意软件即服务（MaaS · 假 Play 商店页与即时通讯分发 · 多阶段加密释放、无图标隐身、HTML 钓鱼覆盖与 `*21*<number>#` 静默呼叫转移劫持 2FA）
* **活跃时间与地区**：2026 年 5 月 9 日至 7 月 21 日（租户 B 设备注册窗口，其中 153 台中有 149 台集中于 5 月单波爆发入网）→ 2026 年 7 月 16 日至 30 日（租户 B 约 14 天短信留存窗口，7 月 25 日单日峰值 562 条短信）→ 2026 年 10 月 28 日由 CloudSEK 公开披露 · 印度（面向印度四大主流电信运营商、八大品牌预算型 Android 13–16 手机用户）· 租户 A 面板记录约 154 台受控设备、约 3,270 条截获短信及数百条凭据收割记录（分析时其新轮换的 Firebase 接收端仅见 1 台设备）；租户 B 暴露的 Firebase 数据库记录 153 台受控设备（签发 157 个序列号）、5,407 条截获短信（单机均值 95 条、峰值 367 条，高峰日均约 400 条，约 4,000 条来自十余家银行、支付银行及电信商短码）且 58% 受害者被激活 `*21#` 呼叫转移
* **涉事软件与样本**：伪装品牌矩阵：约 36 款预置模板（覆盖 9 家公私营银行含专门的 ATM PIN 变体/信用卡提额/全银行通用信用卡应用、“Aadhaar update”KYC 复核、城市燃气/市政水务/电力表更新/电信充值、多款“RTO Challan”交通罚单含 ₹9–10 假缴费页面、虚假“Customer Support”/“Live chat”/“Credit card Apply”）；MaaS 运营控制台：`MR_ROBOT.apk`（`app_name = "MR ROBOT"`，包名 `com.godz.myapplication`，`versionName 4.2`，硬编码许可 `SKY-APP-2026-X9F3`，自签名证书 SHA-256 `FDE290DF3F3575E8359044D5489E67FF189132B9D73F4FF90CF33D297EB65A4F`、`CN=MrRobot, O=MrRobot, C=IN`、alias `MRROBOT`）；受害者外层 Dropper：`com.apkshield.installer.*`（内置本地 VPN 服务 `ApkShieldVpnService`，例示样本签名证书 SHA-256 `CCD0BB059C9DA0AFB433EFFEBC3C9ED76751569F5ABCD1B34D7FC3DAB87FD74B`、`CN=5cf73ecdf1bc839e`，构建样本 SHA-256 `8b8e44431aff7fcf38f67ac30d4c63250e51117861635a8510ea1c897df49488`，每次构建生成随机一次性自签名证书）；高危权限：`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`RECEIVE_SMS`、`READ_SMS`、`SEND_SMS`、`CALL_PHONE`、`MANAGE_OWN_CALLS`、`READ_PHONE_STATE`、`RECEIVE_BOOT_COMPLETED`；网络与 C2 基础设施：控制面板 `mr-panel[.]pages[.]dev`（已下线）与 `mr-panel-bbv[.]pages[.]dev`（v7.0）、构建隧道 `*[.]trycloudflare[.]com/webview-apk`、Telegram 商店机器人 `t[.]me/MRrobottttt070_bot`（“APK Shield”）、Firebase RTDB `baccha-a07d9-default-rtdb[.]firebaseio[.]com`（App ID `824350586695:android:c02716d6605191a80efe62`、API Key `AIzaSyAWx5U6Jxp-UaIALR4TDHVQPQTkltH03yE`、Sender `824350586695`）、FCM 推送与 Telegram 外泄频道

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：MaaS 租户按需编译木马与“Shoot URL”假 Play 商店页分发

* **行为序列与强迫交互**：
  1. 主运营方以分层代理与订阅制运作 `MR ROBOT` MaaS 平台：为每位租户分配带有效期的许可码（如 `SKY-APP-2026-X9F3`），租户在 `MR_ROBOT.apk` 控制台或 Cloudflare Pages Web 面板（v7.0）中从下拉菜单选择目标银行，并选定 `fix_harmful`、`hidden` 或 `visible` 等构建模式后，后端即通过一次性 Cloudflare Tunnel（`*[.]trycloudflare[.]com/webview-apk`）实时编译并重签名为专属品牌木马。
  2. 租户亦可通过 Telegram 自助商店机器人 `APK Shield`（`t[.]me/MRrobottttt070_bot`）浏览约 36 款现成诱饵应用目录，采用“先试用演示版、再联系付费解锁完整版”的商业模式采购。
  3. 租户使用面板 v7.0 新增的 `Generate Shoot URL` 功能，为每一次构建生成高仿 Google Play 商店风格的虚假安装落地页（号称无需搜索即可直接安装），随后通过 WhatsApp 与短信向印度银行客户及普通手机用户群发“Aadhaar update”（强制 KYC 复核）、“RTO Challan”交通罚单或水电燃气缴费链接，诱导点击侧载 APK。
* **真实诱骗原话 / 界面文案**：

> **【MaaS 店面机器人与管理控制台界面文案】**
> * "This is a demo version. Contact us for full paid access."（此为演示版本。请联系我们获取完整付费权限。——Telegram `APK Shield` 机器人试用提示）
> * "APP Verification — Enter your APP ID"（应用验证——请输入您的 APP ID，输入框提示格式：`APP-XXXX-XXXX`）
> * "Licence Active — 26 days remaining"（许可有效——剩余 26 天）
> * "MR ROBOT Dashboard — Remote device & SMS management panel."（MR ROBOT 仪表盘——远程设备与短信管理面板。）
>
> **【仿冒 Play 商店与诱饵主题文案（原文引述）】**
> * "install directly without searching"（无需搜索直接安装——假 Play 商店“Shoot URL”落地页诱导词）
> * 诱饵应用及界面标题包括："Aadhaar update"、"RTO Challan"（含声称收取 ₹9–10 费用的“billing page”版本）、"Customer Support"、"Live chat"、"Credit card Apply"。

#### 阶段 2：Dropper 环境探测、48 小时休眠与无桌面图标释放二阶段载荷

* **行为序列与强迫交互**：
  1. 受害者侧载并打开外层投递器 `com.apkshield.installer.*`（携带 `REQUEST_INSTALL_PACKAGES` 与 `QUERY_ALL_PACKAGES` 权限，并附带用于过滤拦截安全通信的本地黑洞 VPN 服务 `ApkShieldVpnService`）。
  2. 外层应用内嵌基于构建指纹、机型、硬件与运营商名称的反模拟器检测，并强制执行至少 48 小时且需多次启动（3 次启动）的休眠延迟门控（dormancy gate），从而绕过仅观察数分钟的自动化沙箱分析。
  3. 满足运行条件后，外层 Dropper 使用硬编码密钥以 `AES-128-CBC + GZIP` 解密引导 DEX，再解密 `assets/` 目录中约 2.9 MB（熵值 `8.0/8.0`）的加密二阶段载荷为内层 `base.apk`，依据 `target_pkg.txt` 重签名并在设备端侧载安装为随机包名的真实银行木马。
  4. 真实木马安装完成后**不注册桌面启动图标（No launcher icon）**，使其在受害者主屏幕上“消失”，同时通过 `RECEIVE_BOOT_COMPLETED` 实现开机自启驻留，极大延缓预算型手机用户的察觉与卸载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：HTML 钓鱼覆盖页全要素收割与假“核验费”验卡

* **行为序列与强迫交互**：
  1. 隐身驻留的木马向受害者渲染高仿目标银行、电信或交通政务的 HTML 钓鱼覆盖页面。
  2. 钓鱼表单依次诱骗受害者填写完整的个人金融身份档案：姓名、出生日期、手机号、Aadhaar 号码、PAN 卡号、银行卡号、有效期与 CVV、ATM PIN、UPI PIN 以及网银登录凭据；在“RTO Challan”变体中，界面还会以缴纳 ₹9–10 小额罚金为幌子诱导输入上述敏感信息。
  3. 提交表单后，页面进一步展示虚假的“核验费（verification fee）”确认步骤，借此在欺诈交易发生前实时验证受害者所填银行卡号与卡密的有效性。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 虚假银行及 RTO 罚单 HTML 覆盖页要求受害者输入 Aadhaar、PAN、银行卡号/有效期/CVV、ATM PIN、UPI PIN 与网银凭据，并以缴纳 ₹9–10 小额费用或“verification fee”（核验费）流程确认银行卡可正常使用。

#### 阶段 4：5,407 条短信全量截获、`*21*<number>#` 静默呼叫转移与双通道变现

* **行为序列与强迫交互**：
  1. 内层木马借助高优先级短信广播接收器（`RECEIVE_SMS` / `READ_SMS`）全量截获受害者收到的所有短消息，特别是银行与电信商下发的 OTP 动态验证码（租户 B 暴露库在约 14 天内即从 153 台设备截获 5,407 条短信，其中约 4,000 条为银行与电信商短码报文；租户 A 新版数据结构还扩展至相册图片外传、已安装应用清单及电量/唤醒状态上报）。
  2. 为彻底阻断银行在发现大额可疑交易时拨打的电话核实回访（语音 2FA），运营者通过 Firebase Cloud Messaging（FCM）远程指令或木马内置逻辑，在后台利用 `CALL_PHONE` 权限静默拨打运营商无条件呼叫转移指令 `*21*<number>#`，将所有来电悄悄转接至钱骡号码（租户 B 中 58% 的受害设备处于呼叫转移激活状态）。
  3. 窃取到的全部凭据与短信通过同一套归属于该租户的 Firebase Realtime Database（同一租户旗下所有仿冒银行模板共享同一个 Firebase C2 配置）与 Telegram 频道同步回传，运营者可在控制面板中实时调用 `Get SMS`、`Delete SMS`、`Call Forwarding / Disable Forwarding / Forward to number`、`Batch FCM Actions` 与 `Delete All Messages` 操控手机、销毁短信证据并完成资金盗转。
* **真实诱骗原话 / 界面文案**：

> **【C2 控制面板操作指令文案】**
> * `Devices`、`Online Devices`、`Last Seen`、`SIM Slot`、`Get SMS`、`Delete SMS`、`Call Forwarding` / `Disable Forwarding` / `Forward to number`、`Batch FCM Actions`、`Download Shoot APK`、`Generate Shoot URL`、`Change Login PIN`、`Create Sub-Admin App`、`Master Login Limit`、`Expired Only`、`Delete buttons hidden for sub-admins`、`Delete All Messages`、`NEW IN v7.0`。

---

### 真实样本静态逆向与代码对抗特征
* **Dropper 架构与反分析对抗**：
  * **包名与组件**：外层投递器包名 `com.apkshield.installer.*`，包含本地 VPN 过滤服务 `ApkShieldVpnService`；请求 `REQUEST_INSTALL_PACKAGES` 与 `QUERY_ALL_PACKAGES`。
  * **双层加密与载荷结构**：`assets/` 内包含约 `2.9 MB`（香农熵 `8.0/8.0`）的加密 `.dat` 数据、密钥文件与 `target_pkg.txt`。启动后使用硬编码于混淆加载类中的密钥（已知硬编码应用层密钥包括 `X9F3MR2026ADMINVAULTKEY123456789`、`SKYROBOT2026XORKEY7890123456789A`、`MRROB0T2026CRYPT3DKEY78901234567`）以 `AES-128-CBC + GZIP` 解密引导 DEX 与二阶段 `base.apk`。
  * **伪造 ZIP 加密标志（Fake-ZIP-encryption）**：APK 压缩包条目刻意设置加密标记位但实际无口令，导致常规解包工具报错失败，而 Android 系统安装器可正常解析安装。
  * **一次性随机签名与沙箱门控**：每次编译动态签发带有虚假印度公司名与州属信息的随机自签名证书，使基于证书哈希的黑名单拦截失效；同时执行构建指纹/型号/硬件/运营商模拟器检测与 `48 小时 + 3 次启动` 休眠门控。
* **控制端样本与共享 C2 绑定特征**：
  * 运营者控制台 `MR_ROBOT.apk`（`com.godz.myapplication`，`versionName 4.2`）仅申请 `INTERNET` 与 `ACCESS_NETWORK_STATE`，使用独立自签名证书（`CN=MrRobot, O=MrRobot, C=IN`，keystore alias `MRROBOT`），内嵌 React/Vite SPA 控制台入口与租户 ID `SKY-APP-2026-X9F3`。
  * 同一租户构建的不同银行诱饵应用内嵌字节完全一致的 Firebase 配置（`baccha-a07d9-default-rtdb[.]firebaseio[.]com`、`824350586695:android:c02716d6605191a80efe62`、`AIzaSyAWx5U6Jxp-UaIALR4TDHVQPQTkltH03yE`），证明 C2 绑定至租户而非单个诱饵。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Inside "MR ROBOT" - Anatomy of a Malware-as-a-Service Operation Targeting Indian Bank Customers - CloudSEK](https://www.cloudsek.com/blog/inside-mr-robot-malware-as-a-service-targeting-indian-bank-customers)
