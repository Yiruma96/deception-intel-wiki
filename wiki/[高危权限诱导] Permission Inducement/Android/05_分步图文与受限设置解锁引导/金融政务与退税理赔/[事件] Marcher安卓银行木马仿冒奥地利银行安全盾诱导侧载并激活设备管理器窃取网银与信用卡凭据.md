# [事件] Marcher安卓银行木马仿冒奥地利银行安全盾诱导侧载并激活设备管理器窃取网银与信用卡凭据

* **攻击类型**：高危权限诱导 / 凭证钓鱼与安卓银行木马复合攻击（Credential Phishing + Banking Trojan / Device Admin & Overlay）
* **活跃时间与地区**：至少自 2017 年 1 月起持续活跃，2017 年 10 月中下旬集中监测（2017 年 11 月 3 日 Proofpoint 披露）；定向瞄准奥地利银行（`Bank Austria`）、`Raiffeisen Meine Bank` 及 `Sparkasse` 客户；样本 `bit.ly` 短链点击统计显示约 `7%` 访问者进一步点击下载恶意 APK。
* **涉事软件与样本**：
  * **恶意家族与投递文件**：`Marcher`（伪装应用文件名 `BankAustria.apk`）
  * **伪造签名证书**：`Owner` 与 `Issuer` 均为 `CN=Unknown, OU=Unknown, O=Unknown, L=Unknown, ST=Unknown, C=Unknown`；序列号 `1c9157d7`；有效期 `11/02/2017 00:16:46` 至 `03/20/2045 00:16:46`
  * **样本哈希**：分析样本 MD5 `8dfc01cfed545651e3cf73437ab748dc`；签名指纹 MD5 `A8:55:46:32:15:A9:D5:95:A9:91:C2:91:77:5D:30:F6`、SHA-1 `32:17:E9:7E:06:FE:5D:84:BE:7C:14:0C:C6:2B:12:85:E7:03:9A:5F`
  * **钓鱼域名与基础设施**：`bit.ly` 短链跳转至 `sicher97140[.]info` 及系列仿冒 `.top` 域名（如 `online.bankaustria.at.id8817062[.]top`、`id58712[.]top` 等 11 个实例）、`.pw`、`.gdn` 后缀域；钓鱼落地 IP `47.91.92[.]60`、`49.51.37[.]177`、`49.51.37[.]247`、`47.254.128[.]80`；Marcher C2 IP `185.188.204[.]16`
  * **高危权限**：强制锁屏（Device Admin）、收发读写短信、免拨号界面直接发起通话、读写系统设置、读取联系人、精确定位及外部存储读写等

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：短链邮件引流至高仿网银页先窃账密与手机号

* **行为序列与强迫交互**：
  1. 攻击者通过邮件投递 `bit.ly` 短链接以规避安全检测，跳转至嵌入银行品牌字样的高仿网银登录落地页（如 `sicher97140[.]info` 与 `online.bankaustria.at.id*` 系列 `.top` 域名），伪造 `Bank Austria Member of UniCredit` 界面窃取网银登录号（`Verfügernummer`）与 `PIN`。
  2. 受害者提交网银账密后，第二步钓鱼页面随即要求进一步登录并填写个人电子邮箱地址与手机号码，为后续分流移动端安装与 mTan 短信劫持铺路。
* **真实诱骗原话 / 界面文案**：

> **【高仿奥地利银行网银登录钓鱼页界面文本（报告图 1）】**
> * `"OnlineBanking | BusinessNet"` / `"Verfügernummer"` / `"PIN"` / `"Login >"`（网银登录号 / PIN / 登录）
> * `"Wichtige Sicherheitshinweise: Die Login-Seiten der Bank Austria werden verschlüsselt übertragen und beginnen daher mit https://..."`（重要安全提示：奥地利银行登录页面均加密传输并以 `https://` 开头……）

![阶段 1 实景（报告原图）：盗用 Bank Austria 品牌的高仿网银登录钓鱼落地页（要求输入 Verfügernummer 与 PIN）](../../../../assets/report_screenshots/p1_perm/www-proofpoint-com-3268e8e753_702f0797.png)

#### 阶段 2：谎称欧盟反洗钱新规强制下载“银行安全应用”

* **行为序列与强迫交互**：
  1. 在窃得账户与手机号后，钓鱼页面立即弹出虚假安全告警，谎称系统检测到受害者手机未安装强制性“Bank Austria 安全应用”，并搬出“欧盟新反洗钱指引”与“移动网络未加密传输 mTan 短信存在资金损失风险”等说辞制造恐慌。
  2. 页面以“立即安装以免账户被冻结”施压，并提供手机浏览器输入链接或扫描页面二维码两种方式，诱导下载名为 `BankAustria.apk` 的 Marcher 木马安装包。
* **真实诱骗原话 / 界面文案**：

> **【假冒银行反洗钱合规警告与下载引导全文（报告图 4 英文译文）】**
> * `"Dear Customer, The system has detected that the Bank Austria Security App is not installed on your smartphone. Due to new EU money laundering guidelines, the new Bank Austria security app is mandatory for all customers who have a mobile phone number in our system. Please install the app immediately to avoid blocking your account. Follow the instructions at the bottom of this page."`（亲爱的客户：系统检测到您的智能手机未安装 Bank Austria 安全应用。依据欧盟新反洗钱指引，所有在我行登记手机号的客户均必须安装新版 Bank Austria 安全应用。请立即安装，以免账户被冻结。请遵循本页底部操作指引。）
> * `"Why you need the Bank Austria Security App: Due to outdated technology of the mobile network important data such as mTan SMS and online banking connections are transmitted unencrypted. Our security app allows us to transmit this sensitive data encrypted to you, thus increasing the security that you will not suffer any financial loss."`（为何需要该安全应用：因移动网络技术老旧，mTan 短信与网银连接等重要数据以明文传输；我们的安全应用可向您加密传输此类敏感数据，降低您的资金损失风险。）
> * `"Step 1: Download Bank Austria Security App — Download the Bank Austria security app to your Android device. To do this, open the displayed link on your mobile phone by typing in the URL field of your browser or scan the displayed QR code."`（第一步：下载 Bank Austria 安全应用——将显示链接输入手机浏览器地址栏或扫描屏幕二维码即可下载至您的 Android 设备。）

#### 阶段 3：分步图文引导放开未知来源并激活设备管理员

* **行为序列与强迫交互**：
  1. 钓鱼页面下方紧接给出“第 2 步”与“第 3 步”图文操作指南，指导受害者依次进入设备“设置 → 安全/应用程序”，手动勾选开启“未知来源（Unknown sources）”以绕过系统默认侧载拦截。
  2. 随后引导受害者从通知栏或下载文件夹启动 `BankAustria.apk` 完成安装，批准包括收发短信、直接拨号、读写设置及强制锁屏在内的大量敏感权限，并在首次点击“打开”后立即启用设备管理员（Device Administrator）权限。
* **真实诱骗原话 / 界面文案**：

> **【未知来源拆盾与设备管理员激活分步引导全文（报告图 5 英文译文）】**
> * `"Step 2: Allow installation — Open your device's settings, select Security or Applications (depending on the device), and check Unknown sources."`（第二步：允许安装——打开设备设置，选择“安全”或“应用程序”，勾选“未知来源”。）
> * `"Step 3: Run installation — Start the Bank Austria security app from the notifications or your download folder, tap Install. After successful installation, tap Open and enable the device administrator. Finished!"`（第三步：运行安装——从通知栏或下载文件夹启动 Bank Austria 安全应用并点击安装；安装成功后点击打开并启用设备管理员，完成！）

#### 阶段 4：桌面仿冒驻留、网银与商店覆盖层窃取信用卡凭据

* **行为序列与强迫交互**：
  1. 安装完成后，木马在手机主屏幕生成盗用 `Bank Austria` 品牌图标的假安全应用入口实现长期伪装驻留。
  2. 受害者日常打开正版银行应用或 Google Play 商店等非银行应用时，木马在屏幕前端叠加高度仿真的网银登录页或信用卡登记与验证窗口，直接截获银行卡号、持卡人信息及交易验证数据回传 C2（`185.188.204[.]16`），同时配合后台短信权限拦截 mTan 验证码完成跨端盗刷。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 当受害者打开 Google Play 商店或目标银行应用时，覆盖层弹窗盗用对应品牌界面索取信用卡卡号并弹出虚假信用卡验证页诱导补全核验信息。

---

### 真实样本静态逆向与代码对抗特征

* **伪造匿名证书与字符串混淆**：`BankAustria.apk` 使用全字段均为 `Unknown` 的自签名证书（有效期至 2045 年），内部代码采用字符替换（character replacement）混淆关键字符串以规避静态特征匹配。
* **权限组合与防御边界**：样本在安装期集中申请短信收发读写、免确认直接拨号、修改系统设置及设备管理员强制锁屏特权；结合多阶段 Web 钓鱼与侧载合规话术，在跨桌面/移动端场景下穿透单纯依赖短信 mTan 的银行认证防线。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Credential phishing and an Android banking Trojan combine in Austrian mobile attacks - Proofpoint](https://www.proofpoint.com/us/threat-insight/post/credential-phishing-and-android-banking-trojan-combine-austrian-mobile-attacks)
