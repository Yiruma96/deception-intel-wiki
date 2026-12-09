# [事件] Marcher借虚假Flash更新页侧载并弹出高仿网银与支付覆盖层

* **攻击类型**：移动银行木马（Android Banking Trojan）· 网页凭证钓鱼（Credential Phishing）+ 虚假更新/安全组件诱导侧载（Fake Update / Fake Security App Sideloading）+ 恶意覆盖层窃密（Overlay Attack）
* **活跃时间与地区**：2017 年 1 月至 2017 年 11 月（Zscaler 于 2017 年 6 月披露虚假 Adobe Flash 更新变体；Proofpoint 于 2017 年 11 月披露针对奥地利银行用户的复合攻击活动） · 欧洲及全球（重点针对奥地利、德国等地区） · 2017 年 6 月变体可针对超过 40 款金融应用并在 VirusTotal 上检出率低于 20%；Proofpoint 监测的 `bit.ly` 短链统计显示单批诱饵点击下载虚假应用页面的转化率达 7%
* **涉事软件与样本**：
  * **恶意家族**：Marcher Android Banking Trojan（`Trojan-Banker.AndroidOS.Marcher` / `Trojan-Banker.AndroidOS.Marcher.z`）
  * **伪装应用与安装包**：虚假 Adobe Flash Player 更新包（`Adobe_Flash_2016.apk`）、虚假奥地利银行安全应用 `Bank Austria Security App`（`BankAustria.apk`）
  * **受针对机构/应用**：奥地利银行（Bank Austria）、Raiffeisen Meine Bank、Sparkasse、Google Play 商店及超过 40 款金融与支付应用
  * **钓鱼域名与落地页 IP**：`sicher97140[.]info`、`online.bankaustria.at.id8817062[.]top`、`online.bankaustria.at.id8817461[.]top`、`online.bankaustria.at.id8817465[.]top`、`online.bankaustria.at.id8817466[.]top`、`online.bankaustria.at.id8817469[.]top`、`online.bankaustria.at.id58712[.]top`、`online.bankaustria.at.id58717[.]top`、`online.bankaustria.at.id58729[.]top`、`online.bankaustria.at.id87721[.]top`、`online.bankaustria.at.id87726[.]top`（早期还使用 `.pw`、`.gdn` 顶级域名）；落地页 IP 包括 `47.91.92[.]60`、`49.51.37[.]177`、`49.51.37[.]247`、`47.254.128[.]80`
  * **C2 服务器**：`185.188.204[.]16`
  * **签名证书**：自签虚假证书，Owner 与 Issuer 均为 `CN=Unknown, OU=Unknown, O=Unknown, L=Unknown, ST=Unknown, C=Unknown`，Serial `1c9157d7`，有效期 `11/02/2017 00:16:46` 至 `03/20/2045 00:16:46`，证书 MD5 `A8:55:46:32:15:A9:D5:95:A9:91:C2:91:77:5D:30:F6`，证书 SHA-1 `32:17:E9:7E:06:FE:5D:84:BE:7C:14:0C:C6:2B:12:85:E7:03:9A:5F`
  * **高危权限**：设备管理器权限（Device Administrator）、收发/读写短信（Receive/Send/Read/Write SMS）、读取联系人（Read contacts）、不经拨号界面直接发起通话（Initiate phone call without Dialer UI）、读写外部存储、获取精确位置、强制锁屏、读写系统设置、修改 Wi-Fi 与网络连接状态
  * **样本哈希**：分析样本 MD5 `8dfc01cfed545651e3cf73437ab748dc`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与网页凭据钓鱼

* **行为序列与强迫交互**：
  1. 攻击者通过短信（SMS）或电子邮件向目标银行客户发送含有 `bit.ly` 短链接的钓鱼诱饵，利用短链掩盖真实落地页域名并规避早期检测。
  2. 受害者点击链接后跳转至包含目标银行品牌词的仿冒域名（如 `sicher97140[.]info` 或 `online.bankaustria.at.id8817062[.]top`），页面整体盗用奥地利银行（Bank Austria）等机构的品牌标识与网银登录界面布局，要求受害者输入签字人编号（Verfügernummer / signatory number）与 PIN 码。
  3. 当受害者在第一步登录框提交银行账户号与 PIN 后，钓鱼页进入第二步流程，继续诱导受害者提交个人电子邮箱地址与手机号码，为后续推送移动端恶意软件做准备。
* **真实诱骗原话 / 界面文案**：

> **【高仿奥地利银行（Bank Austria）网页钓鱼登录框文案（报告实景图）】**
> * `"OnlineBanking | BusinessNet"`（网银｜企业网银）
> * `"Verfügernummer"` / `"PIN"`（签字人编号 / 个人识别码）
> * `"Wichtige Sicherheitshinweise: Die Login-Seiten der Bank Austria werden verschlüsselt übertragen und beginnen daher mit https://. Kontrollieren Sie vor dem Login immer ob als Inhaber des Sicherheitszertifikates \"UniCredit Bank Austria AG\" angezeigt wird und die Adresszeile des Browsers grün hinterlegt ist."`（重要安全提示：奥地利银行登录页面均加密传输并以 https:// 开头。登录前请始终检查安全证书所有者是否显示为“UniCredit Bank Austria AG”，以及浏览器地址栏是否呈绿色高亮。）

![阶段 1 实景（报告原图）：盗用 Bank Austria 品牌标识的仿冒网银登录钓鱼页，诱导输入签字人编号与 PIN](../../assets/report_screenshots/p2_cred/www-proofpoint-com-3268e8e753_702f0797.png)

#### 阶段 2：虚假安全组件 / Flash 更新诱导下载与侧载

* **行为序列与强迫交互**：
  1. **2017 年 6 月变体（Zscaler 披露）**：恶意软件伪装成 Adobe Flash Player 更新页面并提供 `Adobe_Flash_2016.apk` 下载，通过社工提示诱导用户关闭设备安全限制、允许从第三方来源安装应用。
  2. **2017 年 11 月复合活动（Proofpoint 披露）**：受害者刚提交完银行账户与手机号码后，钓鱼页面立即弹出警示界面，谎称系统检测到其智能手机尚未安装“Bank Austria Security App”。页面以“欧盟反洗钱新规强制要求”以及“移动网络技术过时导致 mTan 短信和网银连接明文传输、存在资金损失风险”为借口，威胁不立即安装将导致账户被冻结（blocking your account）。
  3. 钓鱼页提供 `BankAustria.apk` 的直链及二维码引导下载，并分步列出详细的端侧操作教程：指示用户在手机浏览器输入网址或扫码下载，随后进入设备“设置 → 安全或应用（Settings → Security / Applications）”，勾选“未知来源（Unknown sources）”，再从通知栏或下载文件夹打开 APK 点击“安装（Install）”。
* **真实诱骗原话 / 界面文案**：

> **【虚假 Bank Austria 安全应用强制安装弹窗与分步指引文案（Proofpoint 英文翻译原件）】**
> * `"Dear Customer, The system has detected that the Bank Austria Security App is not installed on your smartphone. Due to new EU money laundering guidelines, the new Bank Austria security app is mandatory for all customers who have a mobile phone number in our system. Please install the app immediately to avoid blocking your account. Follow the instructions at the bottom of this page."`（尊敬的客户，系统检测到您的智能手机尚未安装 Bank Austria 安全应用。根据新的欧盟反洗钱指南，所有在系统中留有手机号码的客户均必须安装新版 Bank Austria 安全应用。请立即安装该应用以免您的账户被冻结。请按本页底部说明操作。）
> * `"Why you need the Bank Austria Security App: Due to outdated technology of the mobile network important data such as mTan SMS and online banking connections are transmitted unencrypted. Our security app allows us to transmit this sensitive data encrypted to you, thus increasing the security that you will not suffer any financial loss."`（为何需要安装 Bank Austria 安全应用：由于移动网络技术过时，mTan 短信与在线银行连接等重要数据均以未加密形式传输。我们的安全应用可将此类敏感数据加密传输给您，从而提高安全性并避免您遭受任何资金损失。）
> * `"Step 1: Download Bank Austria Security App — Download the Bank Austria security app to your Android device. To do this, open the displayed link on your mobile phone by typing in the URL field of your browser or scan the displayed QR code."`（第 1 步：下载 Bank Austria 安全应用——将 Bank Austria 安全应用下载到您的 Android 设备。为此，请在手机浏览器地址栏输入显示的链接或扫描显示的二维码。）
> * `"Step 2: Allow installation — Open your device's settings, select Security or Applications (depending on the device), and check Unknown sources."`（第 2 步：允许安装——打开设备设置，选择“安全”或“应用”（视设备而定），并勾选“未知来源”。）
> * `"Step 3: Run installation — Start the Bank Austria security app from the notifications or your download folder, tap Install. After successful installation, tap Open and enable the device administrator. Finished!"`（第 3 步：运行安装——从通知栏或下载文件夹启动 Bank Austria 安全应用，点击“安装”。安装成功后点击“打开”并启用设备管理器。完成！）

#### 阶段 3：端内权限授权、图标伪装/隐藏与驻留

* **行为序列与强迫交互**：
  1. 在安装过程中，虚假应用向用户索取大量超出正常范围的高危系统权限，包括收发与读写短信、读取联系人、直接发起电话呼叫、强制锁屏、读写外部存储及读写系统设置等。
  2. 安装完成后，钓鱼页第 3 步明确诱导用户点击“打开（Open）”并激活**设备管理器（Device Administrator）**权限，从而赋予木马锁定设备、防止轻易卸载的持久化控制能力。
  3. 激活后，不同变体采取差异化隐藏策略：针对奥地利银行的样本在主屏幕放置盗用银行 Logo 的高仿“Bank Austria Security”图标以继续蒙蔽受害者；而伪装 Flash 更新的变体则直接隐藏自身并移除主菜单图标，同时向 C2 服务器（`185.188.204[.]16`）注册受害设备及元数据并进入休眠等待周期。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：金融/支付覆盖层窃密与二次交易收割

* **行为序列与强迫交互**：
  1. Marcher 在后台经过若干休眠周期后持续监测前台启动的应用列表（Zscaler 分析的变体可监控超过 40 款金融应用）。
  2. 一旦受害者打开目标银行客户端（如 Bank Austria、Raiffeisen Meine Bank、Sparkasse）或 Google Play 商店等支付关联应用，木马立即在正常应用界面之上快速叠加（overlay）从远程服务器加载的高仿登录页面或虚假信用卡验证弹窗。
  3. 高仿覆盖层界面完全复刻目标机构品牌视觉，诱导受害者在毫无察觉的情况下输入网银登录凭据、信用卡卡号及信用卡验证信息（CVV/有效期等）。
  4. 木马将捕获的银行账户凭据、信用卡资料与后台拦截的短信验证码（mTan SMS）一并回传至 C2 服务器，完成账户接管与资金盗刷收割。
* **真实诱骗原话 / 界面文案**：原文未披露覆盖层界面逐字外文文案（报告指出其使用盗用品牌样式弹出“信用卡号输入”及“虚假信用卡验证”页面）。

---

### 真实样本静态逆向与代码对抗特征

* **字符替换字符串混淆（String Obfuscation）**：Proofpoint 对分析样本（MD5: `8dfc01cfed545651e3cf73437ab748dc`）进行静态逆向发现，该 Marcher 样本采用基于字符替换的字符串混淆技术隐藏核心逻辑与配置，结合持续迭代，使得 2017 年 6 月披露的 Flash 伪装变体在 VirusTotal 上的初始引擎检出率低于 20%。
* **动态远程托管覆盖层**：恶意金融覆盖层（Fake Login HTML）并非完全写死在安装包本地，而是由远程服务器托管并动态下发，使攻击者能够按需实时更新仿冒银行登录模板与目标列表。
* **清单权限与签名特征**：
  * 样本使用自签证书签名，签发者与所有者字段全部伪造为 `CN=Unknown, OU=Unknown, O=Unknown, L=Unknown, ST=Unknown, C=Unknown`（有效期长达 2017–2045 年）。
  * 声明的核心危险能力涵盖：`RECEIVE_SMS`、`SEND_SMS`、`READ_SMS`、`WRITE_SMS`、`CALL_PHONE`（不经拨号界面直接外呼）、`READ_CONTACTS`、`WRITE_SETTINGS`、强制锁屏及 Device Administrator 权限，兼顾短信验证码劫持与防卸载驻留。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Credential phishing and an Android banking Trojan combine in Austrian mobile attacks - Proofpoint](https://www.proofpoint.com/us/threat-insight/post/credential-phishing-and-android-banking-trojan-combine-austrian-mobile-attacks)
  * [New Android Marcher Trojan Masquerades as Flash Update - Infosecurity Magazine (quoting Zscaler)](https://www.infosecurity-magazine.com/news/android-marcher-trojan-masquerades)
