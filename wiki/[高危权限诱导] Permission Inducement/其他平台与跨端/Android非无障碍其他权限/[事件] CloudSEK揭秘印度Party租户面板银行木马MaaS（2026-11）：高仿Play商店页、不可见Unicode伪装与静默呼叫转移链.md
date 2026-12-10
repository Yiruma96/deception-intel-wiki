# [事件] CloudSEK揭秘印度Party租户面板银行木马MaaS（2026-11）：高仿Play商店页、不可见Unicode伪装与静默呼叫转移链

* **攻击类型**：Android 多租户银行木马恶意软件即服务（MaaS · 假 Google Play 商店页实时键盘窃密 · 不可见 Unicode 伪装与极简 3 权限首阶段 Dropper、冒充 `com.android.vending` 绕过 Android 13+ 受限设置、禁用 Play Protect 与 `**21*<number>#` 静默呼叫转移）
* **活跃时间与地区**：2026 年 11 月 8 日至 12 日（34 个付费 7–60 天许可审批窗口，其中 19 个租户于 11 月 10 日集中上线）→ 2026 年 11 月 14 日（针对其中 3 家机构的仿冒页与 APK 仍处于在线活跃状态）→ 2026 年 11 月 20 日由 CloudSEK XVigil 公开披露 · 印度（高置信中等评估运营者位于印度境内：页面采用 Hinglish 文本、时区为 `Asia/Kolkata`、服务器托管于印度孟买有线宽带 AS152565 及印度非银金融网段 AS153233）· 共曝光 50 个租户账号（含 34 个付费租户），锁定 6 家印度银行与发卡机构（银行 A 5 租户、发卡机构 B 3 租户、银行 C 2 租户、银行 D 3 租户、银行 E 1 租户、发卡机构 F 1 租户）及政务惠民场景（交通电子罚单 e-challan 3 租户、农民收入补贴计划 1 租户、退休人员生存证明），配合 13 个 Telegram 机器人外泄（其中一个管理员群组接收 26 个品牌租户中 24 个的告警）
* **涉事软件与样本**：伪装应用名称：`"<BANK> CREDIT CARD"`（尾部填充不可见 Unicode 字符）；第一阶段 Dropper：`com.secure.android.manager`（SHA-256 `66b51246f648a25aca8150d82900e37568dc67712ea4341afb7929638368acd7`，仅申请 3 项权限，内含 4.4 MB XOR 加密载荷）；第二阶段 SMS 窃密木马：`com.userdb.customer`（SHA-256 `5fcd3ff3c0a07651041eb79bd8b04aee37d6848f6b77bbad567b6fa9852215ff`，无桌面图标）；双阶段统一签名证书：SHA-1 `927ca44949d7788aa86f9d7f04d7fdacecd1dfb9`（`CN=editor`）；钓鱼落地页与 C2：`hxxp://103.151.199[.]22:8080/customer/?party=<tenant-id>`（AS152565 Joy Services，IP 亦标注为 `103.151.XXX[.]XX`）、WebSocket C2 `ws://103.129.96[.]11:8080/ws`（AS153233，亦标注为 `103.129.XX[.]XX`）、处于 `clientHold` 的面板节点域名 `sanaminfotech[.]onlinenode3.sanaminfotech[.]online`、Firebase 项目 `[redacted][redacted].firebaseio[.]com` 及 13 个 Telegram 机器人

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：租户定制高仿 Play 商店落地页与表单实时按键流式窃密

* **行为序列与强迫交互**：
  1. 欺诈租户在未设登录鉴权的 `Party` 多租户面板中选择目标银行/发卡机构或政务主题、页面模板（Google Play 克隆页、网银门户页或纯下载页）、银行卡收集表单及专属 Telegram 机器人，数分钟内生成专属落地页与品牌 APK，并通过短信或 WhatsApp 投递链接 `hxxp://103.151.199[.]22:8080/customer/?party=<tenant-id>`（裸 IP 加端口直接托管，无域名与 CDN，从而规避域名信誉检查与注册商关停；即便其备用的 WebSocket 域名已处于 `clientHold` 状态，页面仍能回退至裸 IP 继续运行）。
  2. 受害者打开页面后，看到标题为 `"<BANK> CREDIT CARD - Apps on Google Play"` 的高仿 Google Play 商店页面，页面配有被仿冒银行 Logo、4.8 星评分、`"500K+ downloads"` 与 `"Play Protect Verified"` 徽章（部分诱饵横幅甚至盗用联合品牌信用卡卡面图）。
  3. 页面内置表单要求受害者输入母亲姓名、出生日期，随后填写银行卡号、有效期与 CVV。网页脚本在受害者尚未点击提交前即实时将每一次按键流式回传至后台面板，因此即便受害者中途放弃填写仍会泄露完整卡密数据。
  4. 填写完毕后，页面提示受害者“网络门户当前未激活（web portal is inactive）”，并以 Hinglish 文案引导用户下载并安装 4.4 MB 的所谓授权 APK 客户端。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Google Play 商店页与诱骗指引文案】**
> * `"<BANK> CREDIT CARD - Apps on Google Play"`（<银行>信用卡 - Google Play 上的应用——仿冒商店页标题）
> * `"500K+ downloads"` / `"Play Protect Verified"`（50 万+次下载 / 已通过 Play 保护机制验证——伪造信誉徽章）
> * `"web portal is inactive"`（网络门户未激活——诱导从网页转向下载 APK 的借口）
> * `"Kripya authorized Android Application (APK) use karein"`（请使用经授权的 Android 应用程序 (APK)——Hinglish 诱导安装提示）

#### 阶段 2：不可见 Unicode 名称伪装与极简 3 权限侧载首阶段 Dropper

* **行为序列与强迫交互**：
  1. 受害者从假 Play 商店页下载并侧载安装第一阶段 Dropper（`com.secure.android.manager`，约 4.4 MB）。
  2. 该应用显示名称为 `"<BANK> CREDIT CARD"`，并在名称中填充了不可见 Unicode 字符进行视觉伪装与特征干扰；同时整个安装包仅申请 3 项基础权限，使其在安装确认界面显得完全无害，大幅降低受害者的安全警觉。
* **真实诱骗原话 / 界面文案**：

> **【恶意应用标签名称】**
> * `"<BANK> CREDIT CARD"`（内部填充不可见 Unicode 控制字符的伪装应用名称）

#### 阶段 3：冒充 Play Store 绕过 Android 13+ 受限设置并禁用 Play Protect

* **行为序列与强迫交互**：
  1. 受害者启动首阶段 Dropper 后，应用首先检测模拟器、Frida、Xposed 与 Magisk 等分析环境，随后使用 XOR 算法解密内嵌的 4.4 MB 加密资源文件，还原出第二阶段载荷（`com.userdb.customer`）。
  2. Dropper 采用 ThreatFabric 于 2023 年披露的 **SecuriDropper** 技术，在发起本地安装会话时将安装来源伪装成官方 Google Play Store（`com.android.vending`），诱使 Android 13 及以上系统误判其为商店来源应用，从而直接绕过系统针对侧载应用的“受限设置（Restricted Settings）”拦截保护。
  3. 与此同时，Dropper 代码主动关闭 Google Play Protect 的应用校验器，并启动一个本地 VPN 服务，将系统前往 Google Play Store 与 Google Play Services 的校验通信全部路由至“死洞”隧道（dead tunnel）中阻断云端查杀。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：隐藏图标常驻、相册证件窃取与 `**21*<number>#` 静默呼叫转移

* **行为序列与强迫交互**：
  1. 第二阶段载荷 `com.userdb.customer` 安装成功后不创建任何桌面启动图标，并注册监听 9 种开机与电源事件配合守护服务（watchdog service）持续保活。
  2. 收到通过 Firebase Cloud Messaging（FCM）下发的远程指令后，木马将收到的每一条短信（含全部银行 OTP 动态验证码）实时转发至 WebSocket C2（`ws://103.129.96[.]11:8080/ws`）、Telegram 机器人及欺诈者手机号。
  3. 同时，木马打包上传受害者全量短信收件箱与相册照片（受害者手机相册中往往存有银行卡、Aadhaar 与 PAN 身份证件照片），并支持以受害者号码对外发送短信。
  4. 木马构造并执行 USSD 指令 `**21*<number>#` 开启无条件呼叫转移，使银行在风控核验或无卡交易（card-not-present fraud）前拨打的语音核实来电全部静默转接至欺诈者号码。结合假 Play 商店页预先实时窃取的卡号、CVV、出生日期与母亲姓名，攻击者即可完整实施盗刷变现。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征
* **双阶段样本与证书特征**：
  * **Stage 1 Dropper**：包名 `com.secure.android.manager`，SHA-256 `66b51246f648a25aca8150d82900e37568dc67712ea4341afb7929638368acd7`；仅声明 3 项权限；应用名注入不可见 Unicode 填充字符；XOR 解密 4.4 MB 内嵌资源并通过伪装安装来源包名 `com.android.vending` 绕过 Android 13+ Restricted Settings；主动调用组件禁用 Google Play Protect 校验器并启用本地黑洞 VPN 阻断 Play Store/Play Services 通信；内置 Emulator、Frida、Xposed、Magisk 检测。
  * **Stage 2 Payload**：包名 `com.userdb.customer`，SHA-256 `5fcd3ff3c0a07651041eb79bd8b04aee37d6848f6b77bbad567b6fa9852215ff`；无 Launcher Icon；监听 9 项开机/电源广播事件并运行看门狗服务；接收 FCM 远程指令转发短信/OTP、上传全量 SMS 收件箱与相册图片、代发短信以及拼装执行 `**21*<number>#` USSD 呼叫转移指令。
  * **共享签名**：两阶段 APK 均使用同一证书签名，SHA-1 为 `927ca44949d7788aa86f9d7f04d7fdacecd1dfb9`（`CN=editor`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Inside the 'Party' Panel: How Fraudsters Rent Android Banking Trojans to Target Indian Bank Customers - CloudSEK](https://www.cloudsek.com/blog/inside-party-panel-android-banking-trojan-targeting-indian-banks)
* [Weekly Threat Intelligence Advisory: Trojan-as-a-Service Party Panel Bypasses Play Protect - Tata Communications](https://www.tatacommunications.com/hubfs/library/threat-advisory/documents/threat-intelligence-advisory-1-december-2026.pdf)
