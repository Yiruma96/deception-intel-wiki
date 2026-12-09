# [事件] 马来西亚假家政与宠物商城APK伪造FPX跨行支付登录页窃取网银账密

* **攻击类型**：密码框诱导（移动电商假结账页面伪造国家级跨行支付网关 FPX 登录表单窃取网银凭据 + 恶意 APK 短信截获与无障碍/屏幕共享劫持）
* **活跃时间与地区**：2021 年底首次发现（最早样本观测于 2021-09-15 / 2021-10-09），持续活跃至 2022 年 9 月—11 月及后续演进阶段 · 马来西亚（早期唯一目标），后扩展至越南与缅甸 · 累计仿冒 7 家马来西亚本地服务商及 10 余个通用伪造电商站点，初期针对 8 家马来西亚银行（后扩展至 10 家及升级版的 18 家马来西亚银行）、越南 HD Bank 及 4 家缅甸银行；ESET 披露 10 个核心恶意样本（归属 `Android/Spy.SmsSpy.UZ` 与 `Android/Spy.SmsSpy.UJ`），Cyble 进一步披露 3 个扩展样本与 10+ 仿冒站点。
* **涉事软件与样本**：
  * **早期仿冒实体（马来西亚，7 家）**：Grabmaid、Maria's Cleaning、Maid4u、YourMaid、Maideasy、MaidACall（家政保洁服务）与 PetsMore（宠物商店）；后续演进版仿冒通用电商应用 `eCart` 及虚假支付应用（越南）
  * **恶意家族**：`Android/Spy.SmsSpy.UZ`、`Android/Spy.SmsSpy.UJ`（早期 ESET 命名）；升级版集成 `GestureDispatchService` 无障碍控制、Janus WebRTC 屏幕共享模块及 `Paranoid` 开源字符串混淆
  * **包名**：`com.app.great`、`com.app.services`、`com.pets.lover`、`com.company.gamename`、`com.great.blue`、`org.ecrt.cr`（`eCart`）
  * **高危权限**：`READ_SMS`（早期版本仅申请读取短信权限）、诱导设为默认短信应用、Android 无障碍服务（Accessibility Service）权限、屏幕录制/捕获权限（Screen Capture）
  * **分发/钓鱼域名**：`token2[.]club`、`grabamaid-my[.]online`、`maidacalls[.]online`、`petsmore[.]online`、`cleangmy[.]site`、`my-maid4us[.]site`、`yourmaid[.]online`、`hxxps://bestpay-vn[.]store`（越南）、`hxxps://ebanking[.]hdbank.vn`（伪造 HD Bank 登录页）、`hxxps://shopcenter-global[.]com`、`hxxps://worldshopping-global[.]com`、`hxxps://onlineshop-global[.]com`、`hxxps://www[.]weshop-global[.]com`、`hxxps://shopbox-global[.]com`、`hxxps://myshopping-global[.]com`、`hxxps://www[.]mystore-global[.]com`、`hxxps://ecart-global[.]com`、`hxxps://goshop-global[.]com`、`hxxps://everydaystore-global[.]com`、`hxxps://easyshop-global[.]com/`
  * **C2 与远控基础设施**：`muapks[.]online`、`m4apks[.]online`、`maid4uapks90[.]online`、`grabsapks[.]online`、`grabmyapks90[.]online`、`grabmaidsapks80[.]online`、`puapks[.]online`、`meapks[.]xyz`、`124.217.246[.]203:8099`、`hxxps://sgbx[.]online`（越南）、`hxxps://superbunapp[.]com`（升级版钓鱼与 C2）、`hxxps://jimmyserv[.]online`（Janus WebRTC 屏幕共享服务器及管理后台 `hxxps://jimmyserv[.]online/web-admin/`）
  * **核心样本 SHA-256 / MD5 哈希**：
    * `9B4A0019E7743A46B49A4D8704FFD6E064DB2E5D8DB6DA4056F7EAE5369E16F9` / `CB66D916831DE128CCB2FCD458067A7D`（仿 Grabmaid，`com.app.great`）
    * `E949BAC52D39B6E207A7943EC778D96D8811FB63D4A037F70E5B6E6706A12986` / `8183862465529F6A46AED60E1B2EAE52`（仿 Maria's Cleaning，`com.app.great`）
    * `D1017952D1EF0CEEC6C2C766D2C794E8CC4FB61B2FFA10ED6B6228E8CADF0B39` / `B6845141EC0F4665A90FB16598F56FAC`（仿 Maid4u，`com.app.great`）
    * `5F8A54D54E25400F52CE317BFDBBC866E11EA784AB2D5E3BD0A082A53C6B2D7B` / `43727320E8BF756FE18DB37483DAD0A0`（仿 MaidACall，`com.app.services`）
    * `D8BE8F7B8B224FCA2BB3E7632F6B97B67A74202DC4456F8A79A8856B478C0C6E` / `C51BC547A40034F4828C72F37F2F1F39`（仿 MaidACall，`com.app.great`）
    * `A5C7373BE95571418C41AF0DE6A03CE78E82BC1F432E662C0DC42B988640E678` / `4BEC6A07E881DB1A950367BEB1702ADA`（仿 PetsMore，`com.pets.lover`）
    * `DFF93FD8F3BC26944962A56CB6B31246D2121AE703298A86F20EA9E8967F6510` / `4FD6255562B2A29C974235FD21B8D110`（仿 PetsMore，`com.app.great`）
    * `A091B15F008B117167A17A8DB4C19E60BD9C99F1047BC82D60E3FD42157333AE` / `C7DCBD2B7F147A6450C62A8D67207465`（仿 YourMaid，`com.app.great`）
    * `4904C26E90DC4D18AD6A2D291AF2CD61390661B628F202ABFEDDF8056502F64A` / `71341FC2958E65D208F2770185C61D7A`（仿 Maid4u，`com.company.gamename`）
    * `6DB2D526C3310FAD6C857AA1310F74DC0A5FE21402E408937330827ACA2879B7` / `CF3B20173330FEA53E911A229A38A4BC`（仿 Maideasy，`com.great.blue`）
    * `1133bba91d548021a89e8d74173fae9dba254c3da60659c1d17d9021ba9d452e`（2022-11 缅甸语仿家政恶意 APK）
    * `776f98f55e19b5b3f79124415796511703c96633505d6a1cae4614e9a1a70163` / `620e450b2ee36010939106e7a036d442`（`eCart` / `org.ecrt.cr`）
    * `cc3ca9738777afa55bbf0aa340cb41a6f547c50e9a19b6ff0ab498243033104d` / `4d147c9e5fdb943d31f5458e2b9bc3fe`（Cyble 披露的假电商 APK）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社交媒体广告引流与克隆站点引导

* **行为序列与强迫交互**：
  1. 攻击者在 Facebook 等多个社交平台投放虚假家政保洁与宠物商城广告，并在部分变体中引导潜在受害者通过 WhatsApp 联系攻击者控制的手机号。
  2. 受害者随后被导向与马来西亚本地合法服务商高度相似的克隆网页（如 `grabamaid-my[.]online`、`petsmore[.]online` 等）。
  3. **区域演进（2022 年 9 月起）**：除马来西亚外，攻击者将引流站点扩展至越南（如 `hxxps://bestpay-vn[.]store` 冒充正规支付应用官网）与缅甸（保持家政保洁主题），并在后续战役中批量部署超过 10 个通用电商钓鱼站点（如 `ecart-global[.]com`、`worldshopping-global[.]com`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：伪造官方商店按钮诱骗侧载 APK

* **行为序列与强迫交互**：
  1. 克隆网站表面提供类似官方网店的页面外观，但禁止用户直接在网页端下单，仅在页面中放置“从 Google Play 下载应用”的伪造下载按钮（实际上 7 家被仿冒的马来西亚正版服务中，有 5 家在 Google Play 根本没有官方 App）。
  2. 在后期通用电商站点（如 `ecart-global[.]com` 等）上，页面同时展示 Android 与 iOS 下载图标，但 iOS 按钮为无效摆设，点击后不会触发任何下载或跳转至 App Store。
  3. 受害者点击“Google Play”下载按钮后，并未进入官方应用商店，而是直接从攻击者控制的第三方服务器下载恶意 APK，并被要求在 Android 设备上手动开启默认关闭的“允许安装未知应用（Install unknown apps）”选项完成侧载安装。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 仿冒电商网页不提供网页内直接下单功能，而是以引导下载官方移动客户端为由，展示宣称可从 Google Play 获取应用的下载按钮，实则将下载链接指向攻击者控制服务器上的恶意 APK 安装包。

#### 阶段 3：端内无校验登录、权限诱授与伪造 FPX 跨行支付框

* **行为序列与强迫交互**：
  1. **早中期版本（`Android/Spy.SmsSpy.UZ`）**：恶意 App 启动后弹出账号登录界面以营造正规电商观感；服务端不对账号密码做任何真实校验，用户输入任意内容均直接提示成功并进入商品浏览与购物车结算界面（所有价格以马来西亚林吉特 RM 标价）。
  2. **升级版强迫授权（`eCart` / `org.ecrt.cr`）**：应用安装启动后先弹出弹窗要求授予“无障碍服务（Accessibility service）”权限；获权后，界面随后提示用户“配置通知（configure notifications）”，实则将其重定向至系统默认短信应用设置界面，诱骗将恶意 App 设为默认短信应用，紧接着弹出“屏幕捕获/共享（screen capturing）”授权弹窗。登录/注册通过 `hxxps://superbunapp[.]com` 加载页面并从 C2 拉取虚假商品清单展示。
  3. **结账通道锁死与高仿银行登录页呈现**：
     * **早期马来西亚版**：结账时展示“信用卡”与“银行账户直接转账（FPX）”两种支付方式，但研究实测信用卡选项不可点击或无法选用，迫使受害者选择银行转账；随后页面跳转至高仿马来西亚国家级支付网关 FPX（Financial Process Exchange）的支付选择页，列出 8 家（后续增至 10 家，升级版增至 18 家）本地主流银行供选择（含 Maybank、Affin Bank、Public Bank Berhad、CIMB Bank、BSN、RHB、Bank Islam Malaysia、Hong Leong Bank 等），选中银行后弹出对应银行的高仿网银登录框要求输入网银账号与密码。
     * **越南/缅甸变体**：越南样本加载伪造的 HD Bank 网银页面（`hxxps://ebanking[.]hdbank.vn`）；缅甸样本则在 WebView 中加载缅甸语仿冒支付页，覆盖 Kanbawza Bank、Yoma Bank、Ayeyarwady Bank 与 CB Bank 四家银行。
     * **升级版 `eCart`**：结账页提供信用卡、借记卡与 FPX 三种支付方式，针对 18 家马来西亚银行分别定制高仿 FPX 银行登录页。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 受害者选择银行直接转账（FPX）后，界面弹出高仿 FPX 支付页，要求从列出的马来西亚银行列表中选择开户行并输入网银登录凭据；升级版应用在引导授予权限时以“配置通知”为名诱使受害者切换默认短信应用并开启录屏授权。

#### 阶段 4：假报错掩护凭据外传、2FA 短信截获与远程屏幕劫持

* **行为序列与强迫交互**：
  1. 受害者在伪造银行登录框提交网银账号与密码后，前端页面立即弹出“用户名或密码无效”的虚假错误提示以拖延或误导受害者，同时后台已将输入凭据通过 HTTPS 回传至攻击者 C2 服务器（如 `muapks[.]online`、`m4apks[.]online`、`superbunapp[.]com` 等）。
  2. **短信窃取收割 2FA**：早期变体仅申请 `READ_SMS` 权限，通过注册短信广播接收器将设备收到的全部短信（包括银行发来的 2FA / TAC 一次性验证码）转发至 C2 服务器；由于早期样本缺乏删除本地短信的能力，无法隐藏银行登录异常提醒。升级版则通过诱骗设为默认短信应用获得更深度的短信控制能力。
  3. **屏幕共享与远程自动化操作（升级版）**：升级版在获取无障碍与录屏权限后，向 `hxxps://jimmyserv[.]online` 建立 Janus WebRTC 连接（管理端位于 `hxxps://jimmyserv[.]online/web-admin/`），生成 8 位随机 Session ID 与 4 位随机密码并上报设备名称，同时利用 `GestureDispatchService` 无障碍服务响应远端下发的光标移动、文本输入与按钮点击指令，实现远端实时控屏（Cyble 测试时因服务端 Janus 插件配置错误导致该次实测未生效，但完整客户端能力已实装）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 受害者提交网银用户名与密码后，高仿支付页面立即回显错误提示，告知受害者所提供的用户 ID 或密码无效（此时凭据已被外传至攻击者服务器）。

---

### 真实样本静态逆向与代码对抗特征

* **精简权限与无校验伪装架构（ESET 早期样本）**：
  * 早期 `Android/Spy.SmsSpy.UZ` 样本刻意控制权限声明范围，仅申请 `READ_SMS` 一项高危用户权限以降低受害者戒心，但未申请默认短信管理权导致无法删除已收短信；其内置的商店注册/登录界面不连接任何账号校验接口，对任何输入一律放行。
  * 同一恶意代码库在多个马甲包（`com.app.great`、`com.app.services`、`com.pets.lover`、`com.great.blue`）中复用，仅替换商店品牌皮肤、图标与对应的 C2 域名。
* **字符串混淆与远程交互对抗（Cyble 升级版 `org.ecrt.cr`）**：
  * **开源混淆器**：引入开源字符串混淆库 `Paranoid` 对关键字符串进行混淆以对抗静态逆向分析。
  * **无障碍与手势注入类**：实现无障碍服务类 `GestureDispatchService`，用于自动启停屏幕共享授权弹窗，并接收远端 Janus 插件指令执行光标移动、文本输入与点击切换等自动化手势操作。
  * **双通道 C2 与 WebRTC 信令**：应用将钓鱼/日志通道（`hxxps://superbunapp[.]com`，上报权限状态、远程服务器连通状态及回传 Maybank 等银行 FPX 凭据）与屏幕共享通道（`hxxps://jimmyserv[.]online`，生成 8 位随机 Session ID 与 4 位随机密码并附带设备名注册）分离部署。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET Research: Fake E-Shops Prowl for Malaysian Banking Credentials](https://www.welivesecurity.com/2022/04/06/fake-eshops-prowl-banking-credentials-android-malware)
  * [Cyble: Enhanced Arsenal of the Fake E-Shop Campaign](https://cyble.com/blog/elevating-the-stakes-the-enhanced-arsenal-of-the-fake-e-shop-campaign)
