# [事件] 印度 MR ROBOT、GhostBat 交通罚单与婚礼请柬侧载木马

* **攻击类型**：高危权限诱导 · 社交工程侧载（假冒印度 RTO 交通罚单、电子婚礼请柬、Aadhaar KYC 与银行信用卡更新应用，结合假 Google Play 更新页、本地 VPN 黑洞、默认桌面劫持、`*21*` 无条件呼叫转移及短信/UPI 凭据窃取）
* **活跃时间与地区**：2024 年 7 月 – 2026 年 11 月（持续活跃） · 印度（面向印地语与英语 Android 用户；部分电话号码注册集中于西孟加拉邦、比哈尔邦及贾坎德邦，占比约 63%） · **披露定量指标**：
  * **FatBoyPanel（2025-02）**：捕获近 900–1,000+ 个恶意样本、约 1,000 个接收转发短信的手机号码；发现 222+ 个未设鉴权的公开 Firebase 存储桶，暴露约 2.5 GB 敏感数据，波及约 50,000 名印度用户。
  * **GhostBat RAT（2025-09 起复现）**：自 2025 年 9 月至 10 月已识别超 40 个不同混淆与加壳变体。
  * **MR ROBOT MaaS（2026-05 至 2026-10）**：Telegram 商店目录提供约 36 类现成诱饵应用；追踪的两个租赁代理节点中，代理 A 后台累计约 154 台上线设备与约 3,270 条拦截短信；代理 B 暴露的 Firebase 库显示 153 台受害设备（Android 13–16 为主，横跨 8 个手机品牌与印度 4 大运营商；签发 157 个设备序列号；149 台于 2026 年 5 月集中上线），在 2026 年 7 月 16–30 日约 14 天内共截获 5,407 条短信（单日峰值 562 条，约 400 条/日，单机平均 95 条、最高 367 条，其中约 4,000 条来自银行与电信短号），且 **58% 的受害设备被静默开启 `*21#` 呼叫转移**。
* **涉事软件与样本**：
  * **MR ROBOT MaaS 套件（CloudSEK 2026-10）**：
    * Telegram 代理商店与生成器机器人：`t[.]me/MRrobottttt070_bot`（自称 `"APK Shield"`，提供约 36 款银行业、燃气/水电账单、电信充值与 RTO 罚单模板）
    * Web 控制面板 v7.0：`mr-panel[.]pages[.]dev`（已下线）、`mr-panel-bbv[.]pages[.]dev`（在线，React/Vite 单页应用 `"MR ROBOT Dashboard — Remote device & SMS management panel"`）；构建下载经临时 Cloudflare 隧道 `*[.]trycloudflare[.]com/webview-apk`
    * 运营者管理端应用：`MR_ROBOT.apk`（包名 `com.godz.myapplication`，显示名 `"MR ROBOT"`，版本 `4.2`，仅请求 `INTERNET` 与 `ACCESS_NETWORK_STATE`，硬编码授权 ID `SKY-APP-2026-X9F3`；签名证书 SHA-256 `FDE290DF3F3575E8359044D5489E67FF189132B9D73F4FF90CF33D297EB65A4F`，`CN=MrRobot, O=MrRobot, C=IN`，密钥库别名 `MRROBOT`）
    * 受害端外层投放器：`com.apkshield.installer.*`（内置本地 VPN 服务 `ApkShieldVpnService`；示例构建 SHA-256 `8b8e44431aff7fcf38f67ac30d4c63250e51117861635a8510ea1c897df49488`；签名证书 SHA-256 `CCD0BB059C9DA0AFB433EFFEBC3C9ED76751569F5ABCD1B34D7FC3DAB87FD74B`，`CN=5cf73ecdf1bc839e`，每次构建均生成随机一次性伪造印度公司名签名证书）
    * 共享 Firebase C2：`baccha-a07d9-default-rtdb[.]firebaseio[.]com`（App ID `824350586695:android:c02716d6605191a80efe62`，API Key `AIzaSyAWx5U6Jxp-UaIALR4TDHVQPQTkltH03yE`）
    * 高危权限（二阶段内层木马）：`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`（外层）；`RECEIVE_SMS`、`READ_SMS`、`SEND_SMS`、`CALL_PHONE`、`MANAGE_OWN_CALLS`、`READ_PHONE_STATE`、`RECEIVE_BOOT_COMPLETED`（内层）
  * **GhostBat RAT / 假 mParivahan（Cyble 2025-10）**：
    * 伪装应用与文件名：`mParivahan.apk`、`Mparivahan.apk`、`mParivahan-eTicket.apk`、`NextGen_mparivahan.apk`（RTO 交通违章电子罚单）
    * 恶意 APK SHA-256：`98991cd9557116b7942925d9c96378b224ad12e2746ac383752b261c31e02a1f`（三阶段挖矿投放器）、`d3bfcb0fc5cb22a4ba033a38d0cf402bf82bbbc2ab6c8c7481096edd0ccf1563`（Native `.so` 加壳投放器）、`74ad795f95cf6a4f9135698c912c4a862b89121e32b8297f1f1b794db92aefd5`、`fdb81133b158d3850cd29e8cb78e6328e53c6ac3918819f32cf2e8c780edfb02`、`17076b53b38cc7cc2a6d2f4434291bbd08c7281660fa8dfea56ccdfd40d75c34` 等 20 组哈希
    * Telegram Bot 与 Firebase C2：`GhostBatRat_bot`（`bot6751695148:AAHEYUWDN0BKvpvSycVHp_2kcXPhfeZk75o`）、`bot7756409072:AAFQGOT0vQ5gcV1wa2BnTEDsl6KJSBog18w`；`jeuduc-c3310-default-rtdb[.]firebaseio[.]com/`
    * 投递短链与托管 URL：`yxbu02[.]short[.]gy/Govt-Check-challan`、`yxbu02[.]short[.]gy/paychallan`、`tinyurl[.]com/E-ChallanRTO`、`tinyurl[.]com/Payfineonline08`、`tinyurl[.]com/Tap-Here-For-Challan`、`cutlink[.]now/ChaIIan-82`、`explore-delhi[.]github[.]io/Application/mParivahan[.]apk`、多组 GitHub Raw 仓库及被入侵 WordPress 站点
  * **假印度银行信用卡 + XMRig 挖矿木马（McAfee 2025-08）**：
    * 伪装品牌与 APK SHA-256：SBI Credit Card（`2c1025c92925fec9c500e4bf7b4e9580f9342d44e21a34a44c1bce435353216c`）、ICICI Credit Card（`b01185e1fba96209c01f00728f6265414dfca58c92a66c3b4065a344f72768ce`）、Axis Credit Card（`80c6435f859468e660a92fc44a2cd80c059c05801dae38b2478c5874429f12a0`）、IndusInd Credit Card（`59c6a0431d25be7e952fcfb8bd00d3815d8b5341c4b4de54d8288149090dcd74`）、Kotak Credit Card（`40bae6f2f736fcf03efdbe6243ff28c524dba602492b0dbb5fd280910a87282d`）
    * 钓鱼域名与 FCM：`www.sbi.mycardcare.in`、`kotak.mycardcard.in`、`axis.mycardcare.in`、`indusind.mycardcare.in`、`icici.mycardcare.in`；FCM 账号 `469967176169`
  * **SpyMax 婚礼请柬与假 Telegram（CERT-In / CSK Alert CIVA-2025-2216，2025-06）**：
    * 伪装样本：`Wedding Invitation.apk`、假 Telegram `ready[.]apk`（下载自 `https://telegroms[.]icu/assets/download/ready[.]apk`）；包名与 MD5 哈希 `com.cristal.bristral.tristal[.]mistral`（`c58b2bacd7c34ef998497032448e3095`）、二阶段包 `com.android[.]pictach`（`66a7fd9bd39b1ba0c097698b68fd94a7`）、`reputation.printer[.]garmin`（`9C42A99693A2D68D7A19D7F090BD2977`）
    * C2 服务器与高危权限：`104.234.167[.]145`、`154.213.65[.]28:7771`（7860 端口 GZIP 回传）；请求无障碍服务、通知读取权、短信、安装应用包及设为默认主屏幕（Home App）权限
  * **FatBoyPanel（Zimperium 2025-02）**：近 900–1,000+ 个假银行/政府 KYC（Aadhaar/PAN）应用，涵盖 SMS 转发型、Firebase 外泄型与混合型三种变体（IOC 归档于 `Zimperium/IOC/2025-02-FatBoyPanel`）
  * **关联本地实测落盘样本（3 份）**：
    1. `RTO eChallan`（包名 `com.eksctm.android`，交付名 `RTO CHALLAN ONLINE CHECK 07.apk`，`targetSdk=35`，极简 4 权限含 `REQUEST_INSTALL_PACKAGES`，零无障碍，伪造 `O=Google, L=Mountain View, C=US` 自签证书；SHA-256 `392272ef515d2f60f2c058675d637bf63a265800b8e4613ed9f72eeb8ebb323d`；样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/RTO-eChallan-Dropper_392272ef515d_392272ef515d2f60f2c058675d637bf63a265800b8e4613ed9f72eeb8ebb323d.zip` 及 `payloads/RTO-eChallan-Dropper_392272ef515d2f60.apk`）
    2. `WEDDING INVITATION`（包名 `Gelo.fyu.helli`，交付名 `737e2bd3c35a5b3af618b27c50505590.apk`，`targetSdk=31`，零无障碍，南京 NP 重打包证书 `CN=np, L=南京, ST=江苏, C=中国`，含 `assets/ijiami/apk.ijiami-v1.pro.so` 加固壳及 `SYSTEM_ALERT_WINDOW`、`READ_CONTACTS`、`RECORD_AUDIO`、`MANAGE_EXTERNAL_STORAGE` 等高危权限；SHA-256 `ee178473931833066ce4116b6f284b6693c10644201a9553d0430d612c48d682`；样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/WeddingInvitation-SpyNote_ee1784739318_ee178473931833066ce4116b6f284b6693c10644201a9553d0430d612c48d682.zip` 及 `payloads/WeddingInvitation-SpyNote_ee17847393183306.apk`）
    3. `Wedding Invitation` / `Netshield VPN`（包名 `app.yeyvy.vmbf.wh65`，`targetSdk=34`，零无障碍，内置 `VpnService` 组件 `com.netshield.vpn.service.vpn.TunnelService`、192 个微型 DEX 分片与 `libnsk.so`；SHA-256 `3b55697f406cca0e05da75b78f54246728d128aae028101cc97cbb8244ff4adb`；样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/NetshieldVPN_WeddingInvitation_3b55697f406c_3b55697f406cca0e05da75b78f54246728d128aae028101cc97cbb8244ff4adb.zip` 及 `payloads/NetshieldVPN_WeddingInvitation_3b55697f406cca0e.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：MaaS 工业化生成与高发社会工程诱饵触达

* **行为序列与强迫交互**：
  1. **MaaS 按需定制与分层转售（MR ROBOT）**：主控运营者向付费下线代理分发授权 ID（如 `SKY-APP-2026-X9F3`）并维护分级管理面板（支持主管理员与子管理员权限、20 台并发登录上限及到期封锁）。代理在 Telegram 商店机器人 `MRrobottttt070_bot`（`"APK Shield"`）中从约 36 款预置诱饵模板中选择目标银行、水电燃气、电信充值或 RTO 罚单主题，向面板提交 App ID 与应用名，后台经临时 Cloudflare 隧道（`*[.]trycloudflare[.]com/webview-apk`）实时重打包并生成唯一随机签名证书的 `"Shoot APK"` 及专属 `"Shoot URL"` 分发短链。
  2. **四大主流主题群发引流**：
     * **RTO 交通违章电子罚单（GhostBat RAT / 本地实样 `392272ef`）**：攻击者通过 WhatsApp 消息直接发送伪装的 `mParivahan.apk` 或 `RTO CHALLAN ONLINE CHECK 07.apk`，或群发附带短链（如 `yxbu02[.]short[.]gy/Govt-Check-challan`、`tinyurl[.]com/Payfineonline08`、`tinyurl[.]com/Tap-Here-For-Challan`）的钓鱼短信（Smishing），跳转至 GitHub Raw 仓库或被入侵的 WordPress 网站下载恶意 APK。
     * **WhatsApp 电子婚礼请柬（SpyMax / 本地实样 `ee178473`、`3b55697f`）**：通过 WhatsApp 群组或陌生账号向受害者投递图标印有印度传统婚礼图案与天城文 `"शुभ विवाह"`（吉祥婚礼）的 `Wedding Invitation.apk`，利用社交礼仪与熟人赴宴心理诱骗点击查看。
     * **Aadhaar KYC 与银行信用卡钓鱼站（FatBoyPanel / McAfee / MR ROBOT）**：通过高仿官方网站资源（直接拉取官方银行图片与 JS）搭建 `*.mycardcare.in` 钓鱼站点或 `"Aadhaar Update"` 强制实名核验页面，在页面嵌入 `"Get App"` 或 `"Download"` 按钮直接下载伪装银行 APK；另有 SpyMax 变种通过假 Telegram 钓鱼链接（`telegroms[.]icu/assets/download/ready[.]apk`）诱骗下载。
* **真实诱骗原话 / 界面文案**：

> **【MR ROBOT Telegram 商店机器人提示】**
> * `"This is a demo version. Contact us for full paid access."`（“此为演示版本。请联系我们获取完整付费权限。”——代理端租赁提示）
>
> **【MR ROBOT 运营者管理端校验弹窗】**
> * `"APP Verification — Enter your APP ID"`（“应用验证——请输入您的 APP ID”，输入框提示 `"APP-XXXX-XXXX"`）
> * `"Licence Active — 26 days remaining"`（“许可证有效——剩余 26 天”）
>
> **【RTO 交通罚单短链与投递文件诱饵】**
> * 短链路径：`Govt-Check-challan`、`paychallan`、`E-ChallanRTO`、`Payfineonline08`、`Tap-Here-For-Challan`、`payEchallanOnline`
> * 交付文件名：`RTO CHALLAN ONLINE CHECK 07.apk` / 应用显示名 `RTO eChallan`（“RTO 在线交通罚单查询”）
>
> **【McAfee 银行钓鱼网站引导按钮】**
> * `"Get App"` / `"Download"`（“获取应用” / “下载”）

![阶段 1 实景（本机实样提取）：Wedding Invitation 样本 3b55697f406c 的 APK 应用图标，印有印度传统婚礼握手纹样与天城文“शुभ विवाह”（吉祥婚礼）](../../../../assets/samples/android/3b55697f406c_apk_icon.png)

#### 阶段 2：假 Google Play 更新页诱导拆盾与多阶段静默释放

* **行为序列与强迫交互**：
  1. **防分析与潜伏期绕过**：受害者安装外层投放器后，GhostBat RAT 与 MR ROBOT 样本普遍采用故意篡改 ZIP 头（如将压缩方式改为 `"STORE"` 或伪造加密标志位）破坏 JADX/静态解析，并在运行时检查设备架构（排查 `x86`/`x86_64` 模拟器）与构建指纹、运营商名称；MR ROBOT 外层还设置 **48 小时且至少 3 次启动的潜伏门控**，并在安装后隐藏桌面启动器图标。
  2. **假冒应用商店更新与「允许安装未知应用」拆盾**：用户打开伪装应用后，应用首先渲染高仿 `Google Play` 更新页面或弹窗（本地实样 `392272ef` 展示深色卡片 `"New Update Available / Version 3.1.5"`；本地实样 `3b55697f` 通过 `assets/play_install.html` 渲染 `"Google Play — Ready to install"`），以“查看罚单/请柬前须升级最新版本”为由诱导点击 `"Update"` 或 `"Install"`。
  3. **多阶段解密与载荷安装**：用户点击升级并响应 `REQUEST_INSTALL_PACKAGES` 弹窗前往系统设置放行「允许安装未知应用」后，投放器从 `assets/` 中解密二阶段组件（MR ROBOT 采用硬编码密钥以 `AES-128-CBC + GZIP` 解密出引导 DEX 与随机包名 `target_pkg.txt` 指定的内层 `base.apk`；GhostBat RAT 三阶段投放器先以 XOR 解密一级载荷经 `DexClassLoader` 加载，再取加密文件名 `SHA-1` 哈希前 16 字节作为 AES 密钥解密 `classes.zip` 并调用 `PackageInstaller$Session` 安装；另有 GhostBat 变种与 `3b55697f` 分别通过 `.so` 本地库或 `InMemoryDexClassLoader` 动态加载载荷）。SpyMax 婚礼请柬变种则同步解密并安装二阶段包 `com.android[.]pictach`。
* **真实诱骗原话 / 界面文案**：

> **【本地实样 `392272ef`（RTO eChallan）假更新对话框逐字原话】**
> * `"New Update Available"`（“有新版本可用”）
> * `"Version 3.1.5"`（“版本 3.1.5”）
> * `"A new version of the app is ready. Download the update to enjoy improved performance and bug fixes."`（“应用新版本已准备就绪。下载此更新以获得性能提升与漏洞修复。”——底部按钮 `"Install"`）
>
> **【本地实样 `3b55697f`（Netshield VPN / Wedding Invitation）假 Google Play 更新页原话】**
> * `"Google Play"` / `"Google Play — Ready to install"`（“Google Play — 准备安装”）
> * `"Update available"`（“有可用更新”）
> * `"To use this app, download the latest version."`（“要使用此应用，请下载最新版本。”）
> * `"Preparing to install…"` / 按钮 `"Update"`（“正在准备安装……” / “更新”）
> * `"Improved connection reliability across regions. Faster tunnel provisioning on first launch. Refined interface with clearer status feedback."`（“提升跨区域连接可靠性。首次启动更快建立隧道。优化界面并提供更清晰的状态反馈。”）

![阶段 2 实景（本机实拍）：RTO eChallan 样本 392272ef515d 运行期弹出“New Update Available / Version 3.1.5”假更新诱导框，底部设有紫色“Install”按钮](../../../../assets/samples/android/392272ef515d_emu_step1.png)

#### 阶段 3：宗教祝福劫持默认桌面、本地 VPN 黑洞与小额核验套取 UPI PIN

* **行为序列与强迫交互**：
  1. **宗教婚礼请柬诱设默认桌面（SpyMax / 本地实样 `3b55697f`）**：在 `Wedding Invitation` 变种中，本地实样 `3b55697f` 通过 `assets/launcher.html` 展示红金佩斯利纹样婚礼请柬与心形徽章，用印地语宗教祈福话术将系统「设为默认主屏幕应用（Home App）」包装为婚礼吉祥开场仪式，诱导用户交出桌面控制权以驻留防清理；SpyMax 同样诱导设为默认主屏幕并索取无障碍服务与通知访问权。
  2. **本地 VPN 黑洞阻断防护（MR ROBOT / 本地实样 `3b55697f`）**：MR ROBOT 外层 `ApkShieldVpnService` 与 `3b55697f` 的 `com.netshield.vpn.service.vpn.TunnelService` 诱导用户点击 `"Enable VPN"` 批准系统 `VpnService` 网络连接请求，在本地建立 VPN 黑洞过滤/阻断安全软件通信。
  3. **强索通信权限与小额验证钓鱼覆盖层（GhostBat / MR ROBOT / McAfee / FatBoyPanel）**：恶意应用弹出权限申请框强制索要 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE` 等权限，随后展示高度仿真的 `mParivahan` 罚单页面或银行卡/Aadhaar KYC 核验界面：
     * 要求输入手机号、车辆信息、Aadhaar 号、PAN 卡号、信用卡/借记卡号、有效期、CVV、ATM PIN 与网银凭据；
     * **₹1–₹10 卢比小额验证圈套**：GhostBat RAT 与 MR ROBOT RTO 罚单变种展示仅需支付 **₹1**（或 **₹9–₹10**）的小额所有权核验/罚单费用，受害者点击 `"Pay now"` 后进入高仿 UPI 支付与 **UPI PIN** 输入界面，骗取交易 PIN 码；
     * **48 小时拖延安抚话术**：假银行信用卡应用在受害者提交卡密后跳转假卡片管理页，提示「将在 48 小时内收到确认邮件」以麻痹受害者、拖延报案挂失窗口。
* **真实诱骗原话 / 界面文案**：

> **【本地实样 `3b55697f`（`assets/launcher.html`）宗教祝福劫持默认桌面原话】**
> * 页面标题与徽章：`Shubh Aarambh`（印地语 `शुभ आरंभ`，“吉祥的开端”） / `❤ आमंत्रण · Invitation ❤`
> * `"Bless This Setup"`（“为此次设置祈福”）
> * `"ॐ इस उपकरण को आशीर्वाद दें — कृपया इस ऐप को अपने डिफ़ॉल्ट लॉन्चर के रूप में चुनें।"`（“为这台设备祈福——请选择本应用作为您的默认桌面启动器。”）
> * `"आरंभ करें ✦ Opening system..."`（“开始 ✦ 正在打开系统……”）
> * VPN 激活按钮：`Netshield VPN` / `"Enable VPN"`（“启用 VPN”）
>
> **【GhostBat RAT 伪装 mParivahan 小额 UPI 核验诱骗文案】**
> * 界面提示要求支付 `₹1` 进行车辆/身份核验，操作按钮为 `"Pay now"`（“立即支付”），点击后跳转假 UPI PIN 输入页。
>
> **【McAfee 披露假银行卡提交通道后的拖延安抚文案】**
> * `"You will receive email confirmation within 48 hours"`（“您将在 48 小时内收到电子邮件确认。”）

#### 阶段 4：短信 OTP 拦截、`*21*` 呼叫转移反制风控与后台 XMRig 挖矿

* **行为序列与强迫交互**：
  1. **高优先级短信拦截与双通道外泄**：木马注册高优先级短信广播接收器，扫描历史短信中含银行关键字的内容并实时监听新收短信；窃取的银行 OTP 与凭据通过三种路径回传——直接转发至攻击者控制的印度本地手机号码（FatBoyPanel 约 1,000 个接码号；GhostBat RAT 按指令转发）、写入攻击者名下的 Firebase Realtime Database（`baccha-a07d9-default-rtdb`、`jeuduc-c3310-default-rtdb` 或 FatBoyPanel 222+ 个公开存储桶），或推送至 Telegram 机器人与 C2 端口（如 SpyMax 通过 GZIP 压缩将 `/Config/sys/apps/log/log-yyyy-mm-dd.log` 中的按键记录、联系人、短信与通知外传至 `104.234.167[.]145` / `154.213.65[.]28:7771` 端口 7860）。
  2. **静默拨打 `*21*<号码>#` 阻断银行语音回访**：MR ROBOT 恶意应用直接调用电话控制权限静默执行运营商无条件呼叫转移指令 `*21*<攻击者号码>#`，将受害者所有来电（包括银行发起大额转账核实风控电话与语音验证码）悄然转移至钱骡号码；仅在 Affiliate B 代理的 153 台设备中就有 58% 被激活该功能。
  3. **FCM 远控静默挖矿（GhostBat RAT / McAfee 假银行卡变种）**：部分变种通过 Firebase Cloud Messaging（如 FCM 账号 `469967176169`）接收远程指令，从 3 个硬编码 URL 下载加密的 `.so` 二进制文件，不经常规动态库加载而是直接通过 Java `ProcessBuilder` 传入与开源门罗币（Monero）矿工 `XMRig`（RandomX 算法）完全一致的命令行参数与矿池地址，在受害者手机后台静默挖矿。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的额外交互话术（所有窃密、呼叫转移与挖矿操作均在隐藏图标或后台静默完成）。

---

### 真实样本静态逆向与代码对抗特征

* **MR ROBOT 容器级伪加密与三层密钥加载机制（CloudSEK 2026-10）**：
  * **假 ZIP 加密破坏静态解包**：构建器在 APK 归档条目头部置入加密标志位但实际不设密码，导致常规解包与反编译工具报错退出，而 Android 系统安装器可正常校验安装。
  * **外层 `com.apkshield.installer.*` 延迟解密链**：内置 `ApkShieldVpnService` 本地 VPN 黑洞服务，读取 `assets/` 内高熵加密载荷（约 2.9 MB，熵值 8.0/8.0）及随机目标包名配置文件 `target_pkg.txt`，配合硬编码密钥（`X9F3MR2026ADMINVAULTKEY123456789`、`SKYROBOT2026XORKEY7890123456789A`、`MRROB0T2026CRYPT3DKEY78901234567`），在通过模拟器特征（`Build.FINGERPRINT`、机型、硬件、运营商名）与 48 小时/3 次启动门控检查后，先用 AES-128-CBC + GZIP 解密引导 DEX，再解密释放并诱导安装内层 `base.apk`。
  * **同一代理全目录共享单 C2 架构**：同一代理构建的不同银行诱饵 APK 内嵌字节完全一致的 Firebase 配置（如 `baccha-a07d9-default-rtdb[.]firebaseio[.]com`），仅替换应用名、图标、目标包名与 HTML 覆盖层。
* **GhostBat RAT 三阶段加密释放与 Native `.so` 运行时解析（Cyble 2025-10）**：
  * **ZIP 中央目录篡改**：修改中央目录（Central Directory）与本地文件头的压缩方法字段为 `"STORE"`，导致 JADX 抛出无效 ZIP 头异常。
  * **三阶段投放器（`98991cd955...`）**：一阶段先检测 `x86` / `x86_64` 架构退出以对抗模拟器，长整数数组混淆字符串后 XOR 解密一级载荷经 `DexClassLoader` 加载；二阶段从 `assets` 读取加密文件，**以加密文件名的 `SHA-1` 哈希前 16 字节作为 AES 密钥**解密生成 `classes.zip`；三阶段通过 `PackageInstaller$Session` 会话安装最终 `mParivahan` 载荷并下载挖矿模块。
  * **Native 加壳变体（`d3bfcb0fc5...`）**：一阶段 `.so` 库在内存中 XOR 解密构造 API 名称并通过 JNI（如 `FindClass`）动态解析调用，再从 `assets` 解密二阶段 `.so` 二进制文件并以 `System.load` 加载，最终安装窃密与挖矿载荷。
* **本地在野实样静态指纹与对抗特征**：
  * **`RTO eChallan`（`com.eksctm.android`，SHA-256 `392272ef515d...`）**：`5,060,723` 字节，含 `896` 个 ZIP 条目、1 个 `classes.dex` 与 `META-INF/CERT.RSA`；采用**非标准 ZIP 压缩方法**致使常规通用 ZIP/APK 静态解析器在首个非常规压缩条目处中止；`targetSdk=35` 却仅声明 4 项权限（`a11y=0`、`admin=0`、`vpn=1`），签名证书伪造 `Organization: Google, Locality: Mountain View, State/Province: California, Country: US`，DEX 命中 `a11y_find_by_text`、`package_installer_session` 与 `vpn_service_prepare`。
  * **`WEDDING INVITATION`（`Gelo.fyu.helli`，SHA-256 `ee1784739318...`）**：`7,250,425` 字节，`targetSdk=31`，采用国内常见重打包与加固特征——签名证书为南京 NP 管理器证书（`CN=np, OU=np, O=np, L=南京, ST=江苏, C=中国`），且打包内含 `assets/ijiami/apk.ijiami-v1.pro.so` 爱加密加固壳致使常规 `classes.dex` 缺失（`dex_count=0`），Manifest 无障碍零声明（`a11y=0`）但声明 `SYSTEM_ALERT_WINDOW`、`READ_CONTACTS`、`RECORD_AUDIO` 与 `MANAGE_EXTERNAL_STORAGE`。
  * **`Netshield VPN / Wedding Invitation`（`app.yeyvy.vmbf.wh65`，SHA-256 `3b55697f406c...`）**：仅 `1,569,332` 字节却包含 `192` 个微型 DEX 分片与 `libnsk.so`，`assets/` 目录直接明文携带诱骗网页 `launcher.html` 与 `play_install.html`；清单声明 `BIND_VPN_SERVICE`（`com.netshield.vpn.service.vpn.TunnelService`）与 `REQUEST_INSTALL_PACKAGES` 而无无障碍服务（`a11y=0`），同时含有 `InMemoryDexClassLoader`、`DevicePolicyManager.resetPassword` 及 `bank` / `cvv` / `credit_card` 字段串。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CloudSEK: Inside "MR ROBOT" — Anatomy of a MaaS Operation Targeting Indian Bank Customers (2026-10-28)](https://www.cloudsek.com/blog/inside-mr-robot-malware-as-a-service-targeting-indian-bank-customers)
  * [Cyble: GhostBat RAT — Inside the Resurgence of RTO-Themed Android Malware (2025-10-14)](https://cyble.com/blog/ghostbat-rat-inside-the-resurgence-of-rto-themed-android-malware)
  * [McAfee Labs: Android Malware Targets Indian Banking Users to Steal Financial Info and Mine Crypto (2025-08-04)](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/android-malware-targets-indian-banking-users-to-steal-financial-info-and-mine-crypto)
  * [CERT-In / CSK: SpyMax Android Malware (`Wedding Invitation.apk`) Alert CIVA-2025-2216 (2025-06-25)](https://www.csk.gov.in/alerts/SpyMax_android_malware.html)
  * [Zimperium: Mobile Indian Cyber Heist — FatBoyPanel and His Massive Data Breach (2025-02-04)](https://zimperium.com/blog/mobile-indian-cyber-heist-fatboypanel-and-his-massive-data-breach)
* **真实下载样本**：
  * **RTO eChallan 极简 4 权限投放器**（`MalwareBazaar_Live_2026`，2026-01-03 捕获，`com.eksctm.android`）
    * APK SHA-256：`392272ef515d2f60f2c058675d637bf63a265800b8e4613ed9f72eeb8ebb323d`
    * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/RTO-eChallan-Dropper_392272ef515d_392272ef515d2f60f2c058675d637bf63a265800b8e4613ed9f72eeb8ebb323d.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/RTO-eChallan-Dropper_392272ef515d2f60.apk`
  * **WEDDING INVITATION 南京 NP 证书加壳木马**（`MalwareBazaar_Live_2026`，2026-11-17 捕获，`Gelo.fyu.helli`）
    * APK SHA-256：`ee178473931833066ce4116b6f284b6693c10644201a9553d0430d612c48d682`
    * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/WeddingInvitation-SpyNote_ee1784739318_ee178473931833066ce4116b6f284b6693c10644201a9553d0430d612c48d682.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/WeddingInvitation-SpyNote_ee17847393183306.apk`
  * **Netshield VPN / Wedding Invitation 默认桌面劫持与本地 VPN 样本**（`MalwareBazaar`，2026-03 捕获，`app.yeyvy.vmbf.wh65`）
    * APK SHA-256：`3b55697f406cca0e05da75b78f54246728d128aae028101cc97cbb8244ff4adb`
    * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/NetshieldVPN_WeddingInvitation_3b55697f406c_3b55697f406cca0e05da75b78f54246728d128aae028101cc97cbb8244ff4adb.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/NetshieldVPN_WeddingInvitation_3b55697f406cca0e.apk`
