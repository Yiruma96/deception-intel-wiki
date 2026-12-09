# [事件] CYFIRMA披露印度KYCShadow假实名核验木马（2026-04）：本地VPN流量劫持叠加OTP与金融凭证收割链

* **攻击类型**：仿冒银行 KYC 实名核验侧载钓鱼与本地 VPN 全隧道流量劫持（两阶段 XOR 解密投递、`VpnService` 干扰安全校验、Capacitor WebView 分步收割、Native 加密回传与 FCM/USSD 远控）
* **活跃时间与地区**：2025-12-20（`jsonapi[.]biz` 注册，2026-02-18 更新；关联历史域名 `jsonserv[.]xyz` 注册于 2025-06-13、`jsonserv[.]biz` 注册于 2025-09-09）至 2026-04-24（报告发布日期） · 印度（主要通过 WhatsApp 分发针对印度银行用户，报告评估与早期 RTO e-Challan 欺诈活动存在明确基础设施与前端代码复用；主载荷解密后约 4.49 MB，报告未披露具体感染规模或涉案金额）
* **涉事软件与样本**：
  * **恶意家族与伪装主题**：`KYCShadow`（仿冒 `"Banking KYC"` 实名核验服务，内置 Next.js 前端页头保留 `"EChallan app"` 标识）
  * **一阶段 Dropper**：包名 `com.***appad.andr`（`versionCode 2`、`versionName "1.023"`，target/compileSdk `35`/Android 15），SHA-256：`34479b18597f1a0deb5d55b8450bc21af1d1f638c4ceca1ee19e6f5ac89d6be2`
  * **二阶段主载荷（Dropped APK）**：包名 `com.am5maw3.android`（`versionCode 1`、`versionName "8.37"`，compileSdk `35`/Android 15、minSdk `23`），SHA-256：`1d261b45e73b5b712becb12ed182ec89d3dd0d73143a2dd8ff5512da489a50eb`
  * **C2 与跟踪标识**：主 C2 `https[:]//jsonapi[.]biz`（关联历史 C2 `jsonserv[.]biz`、`jsonserv[.]xyz`）；Agent ID `XGEKKWB3`；集成 Firebase Cloud Messaging（`strings.xml` 内嵌 `project_id`、`google_api_key`、`google_app_id`）
  * **关键组件与原生库**：`SecureVpnService`、`InstallReceiver`、`MainActivity`、`BridgeActivity`、`AgentService`、`AgentCore`、`IncomingDataHandler`、原生库 `libnative-lib.so`
  * **高危权限**：`REQUEST_INSTALL_PACKAGES`、`<queries>` 查询 `com.am5maw3.android`、`BIND_VPN_SERVICE`（全隧道 `10.0.0.2` / `0.0.0.0/0` / DNS `8.8.8.8`）、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_PHONE_STATE`、`CALL_PHONE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WAKE_LOCK`、`com.google.android.c2dm.permission.RECEIVE`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：WhatsApp 假 KYC 引流与 Dropper 强制更新屏拦截

* **行为序列与强迫交互**：
  1. 攻击者通过 WhatsApp 等即时通讯平台向印度银行用户分发伪装成“Banking KYC”银行实名合规核验工具的一阶段 Dropper APK（`com.***appad.andr`）。
  2. 受害者侧载安装并首次启动 Dropper 后，应用立即弹出欺骗性的“Update Required”全屏界面，仅提供单一操作按钮 `"Install Update"`，制造必须更新才能继续核验的强迫交互。
* **真实诱骗原话 / 界面文案**：

> **【Dropper 假更新诱导界面文案】**
> * 界面标题：`"Update Required"`（“需要更新”）
> * 单一操作按钮：`"Install Update"`（“安装更新”）

![阶段 1 实景（报告原图）：KYCShadow 全链条攻击流程概览（涵盖 WhatsApp 钓鱼、假更新诱导、本地 VPN 激活与多阶段凭证及 OTP 窃取）](../../../../assets/report_screenshots/p1_perm/www-cyfirma-com-33c1293c5b_f7348d57.png)

#### 阶段 2：诱导授权本地全隧道 VPN 干扰安全校验并静默释放隐藏主载荷

* **行为序列与强迫交互**：
  1. 用户点击 `"Install Update"` 后，应用随即触发系统 VPN 连接确认弹窗；一旦同意，内置 `SecureVpnService` 立即建立虚拟网络接口（IP `10.0.0.2`、DNS `8.8.8.8`、全流量路由 `0.0.0.0/0`），将整机入站与出站数据包全部导入应用内连续循环处理，从而劫持网络并干扰 Google Play Protect 等云端信誉检测服务。
  2. 随后应用诱导用户授予 `"Install unknown apps"`（安装未知应用）权限。授权后，Dropper 检查目标包 `com.am5maw3.android` 是否存在；若未安装，则以自身包名派生 32 字节对称密钥对内嵌加密资产进行循环 XOR 解密，先写入私有目录下的 Unicode 混淆临时文件 `ṩỹṧ꙱ṫḗṃ.tmp`，再调用 `PackageInstaller` 会话流静默安装约 4.49 MB 的主载荷。
  3. 非导出广播接收器 `InstallReceiver` 监听 `PACKAGE_ADDED` 确认部署成功后在后台拉起主载荷；主载荷故意省略 `LAUNCHER` 类别使其从桌面与应用抽屉完全隐身。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 动态分析记录显示，应用在点击更新后连续弹出系统 VPN 连接请求框及“Install unknown apps”（安装未知应用）授权提示，借更新流程掩护接管网络与静默释放二阶段载荷。

![阶段 2 实景（报告原图）：Dropper 样本 AndroidManifest 配置片段（声明包名 com.***appad.andr、versionName 1.023 及目标 SDK 35）](../../../../assets/report_screenshots/p1_perm/www-cyfirma-com-33c1293c5b_8dfd1bf4.png)

#### 阶段 3：主载荷索取短信/通话/电池豁免权限并渲染多步 WebView 钓鱼表单

* **行为序列与强迫交互**：
  1. 隐藏主载荷 `com.am5maw3.android` 启动后立即连续请求短信读取/接收/发送（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`）与通话控制（`READ_PHONE_STATE`、`CALL_PHONE`）权限，同时通过 `requestBatteryExemption()` 诱导用户豁免系统电池优化（结合 `WAKE_LOCK`），确保即使 Dropper 被卸载也能独立常驻后台。
  2. 授权完成后，`MainActivity` 与 `BridgeActivity` 启动 Capacitor WebView 加载内嵌 Next.js 静态构建页面（其 HTML 页头仍留有 `"EChallan app"` 复用痕迹），分三步递进收割敏感信息：
     * 第一步 `"Account Verification"`：诱骗输入手机号与 ATM PIN；
     * 第二步（账户核验续页）：诱骗输入印度国民身份号 Aadhaar number 与出生日期（Date of birth）；
     * 第三步 `"Card Verification"`：诱骗输入银行卡号、有效期（Expiry date）、CVV 与 ATM PIN；
     * 全部提交后，界面切换至虚假核验中确认页，要求受害者等待 24 小时处理通知。
* **真实诱骗原话 / 界面文案**：

> **【WebView 高仿 KYC 分步表单界面文案】**
> * 应用主题标识：`"Banking KYC"`（“银行 KYC 实名核验”） / 页头残留标题 `"EChallan app"`
> * 分步表单标题：`"Account Verification"`（“账户核验”）、`"Card Verification"`（“银行卡核验”）
> * 虚假完成提示：`"verification in progress"`（“核验正在进行中”——原文转述提示用户等待 24 小时处理并留意完成通知）

#### 阶段 4：本地加密回传凭证、实时短信转发与 FCM/USSD 远控接管

* **行为序列与强迫交互**：
  1. 用户录入的金融与身份数据经 Capacitor 桥接层汇总为包含 `device_id`、`log_type`、`content` 与 `timestamp` 的 JSON 对象，使用从 `libnative-lib.so` 动态读取的密钥本地加密后包装为 `encrypted` 字段，通过 HTTP POST 异步回传至 `https[:]//jsonapi[.]biz`。
  2. 高优先级广播接收器 `IncomingDataHandler` 实时拦截 `SMS_RECEIVED` 并以 `SMS_INTERCEPT` 上报发件人、正文与卡槽信息；若 `SharedPreferences` 键 `auto_sms_fwd_no` 已配置转发号码，则自动调用 `nativeSendSms` 实时转发 OTP；另支持查询 `content://sms/inbox` 全量导出收件箱（`SMS_LOG_FETCH`）。
  3. `AgentService` 接收来自 Firebase Cloud Messaging（`com.google.firebase.MESSAGING_EVENT`）的远控消息并交由 `AgentCore.ProcessCommand` 执行，涵盖 `SET_SMS_FORWARD`、`STOP_SMS_FORWARD`、`GET_SMS_LOGS`、`SEND_SMS`、`MAKE_CALL`（`TelecomManager.placeCall()`）、`RUN_USSD`（支持 `*21*<number>#` 开启呼叫转移、`#21#` 关闭及 `*#21#` 状态查询）、`SYNC_STATUS` 与心跳 `PING`（上报在线状态及电量 `PONG`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程后台静默执行）。

---

### 真实样本静态逆向与代码对抗特征

* **两阶段释放与包名绑定 XOR 解包**：
  * Dropper 以 `com.***appad.andr` 逐字节与 `'Z'` 及 `(i * 7)` 异或派生 32 字节对称密钥，确保加密资产仅在原包名上下文中被解包；经 `PackageInstaller` 会话流提交安装 `ṩỹṧ꙱ṫḗṃ.tmp` 暂存的二阶段包 `com.am5maw3.android`。
* **本地 VPN 全流量接管机制**：
  * `SecureVpnService` 构建 `10.0.0.2` / `0.0.0.0/0` 全隧道并循环读取数据包，在端侧形成可控流量截留层，可选择性阻断安全厂商或 Google Play Protect 的外联信誉校验请求。
* **Native 原生库隐匿与 Capacitor 混合架构**：
  * 相较早先 `jsonserv[.]xyz`/`jsonserv[.]biz` 活动使用 Base64 碎片混淆，本案主载荷将敏感配置移入 `libnative-lib.so`：通过 `getNativeUrl` 逐字符拼接 `https://jsonapi.biz`、`getNativeAgentId` 返回硬编码 `XGEKKWB3`、`getNativeKey` 返回重复 `0-f` 十六进制模式，并由 `getEnvironment()` 插件暴露给 Next.js 前端；短信发送与 USSD 亦封装于原生函数 `nativeSendSms` 与 `nativeRunUssd`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [KYCShadow: An Android Banking Malware Exploiting Fake KYC Workflows for Credential and OTP Theft - CYFIRMA](https://www.cyfirma.com/research/kycshadow-an-android-banking-malware-exploiting-fake-kyc-workflows-for-credential-and-otp-theft)
