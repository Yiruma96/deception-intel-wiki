# [事件] Acecard银行木马新变种在社交与支付应用投射覆盖层诱导拍摄手持身份证自拍照突破实名风控案

* **攻击类型**：高危权限诱导 / 覆盖层钓鱼与“手持证件自拍”实名绕过（Device Admin Persistence + Overlay Phishing + Selfie-with-ID Harvesting）
* **活跃时间与地区**：2014 年 2 月首次发现初代样本，2015 年 5 月起大规模爆发，2016 年 10 月披露手持身份证自拍新变种 · 重点打击澳大利亚（造成当地银行网络攻击显著激增的单一主因），同时波及俄罗斯、德国、奥地利、法国及亚太/欧美多国 · 仅 2015 年 5 月至 9 月即有超过 6,000 名用户遭攻击，家族累计迭代超 10 个版本，覆盖约 30 家银行及支付系统
* **涉事软件与样本**：恶意家族 `Acecard`（Android 银行木马，迭代 10+ 个版本）；伪装载体为成人视频应用、播放特定视频所需的解码器/插件或 `Adobe Flash Player`（Android 版已于 2012 年停更）以及通过混入 Google Play 的下载器木马分发；核心诱导目标应用包括 `Google Play`、`Google Play Music`、`PayPal`、`Gmail`、`WhatsApp`、`Viber`、`Instagram`、`Skype`、`Facebook`、`Twitter` 及约 30 个移动银行与支付系统；核心提权权限为 Android 设备管理器权限（Device Administrator privileges）；原始报告未公布具体包名与 SHA-256 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装视频解码插件与停更 Flash Player 诱导下载侧载

* **行为序列与强迫交互**：
  1. 不同于常见的垃圾邮件传播，`Acecard` 主要伪装成看似实用的应用或组件进行扩散，最常见的是伪装成成人视频应用、观看特定在线视频所必需的解码器/插件（codec/plug-in），或早已于 2012 年停止研发的 `Adobe Flash Player` for Android。
  2. 此外，安全研究人员还在 Google Play 官方商店中发现了专门用于在后台下载 `Acecard` 的木马下载器（dropper/downloader），进一步扩大了感染面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：隐藏桌面图标并循环索取设备管理器权限以阻碍卸载

* **行为序列与强迫交互**：
  1. 受害者运行该恶意应用后，程序不会提供正常视频功能（例如伪装 Flash Player 的版本运行后除显示图标外无实际内容），而是立即从系统桌面启动器（home launcher）隐藏自身应用图标。
  2. 随后木马持续循环弹出系统**设备管理器权限（device administrator privileges）**激活请求，迫使受害者授予管理员特权，从而大幅提高后续卸载与清理难度。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：轮询主流社交与支付应用启动并在顶层投射虚假绑卡/登录覆盖层

* **行为序列与强迫交互**：
  1. 木马在后台静默运行并持续监测特定合法应用的前台启动状态，覆盖目标不仅包括约 30 款移动银行与支付系统，还涵盖即时通讯（`WhatsApp`、`Viber`、`Instagram`、`Skype`）、社交网络（`Facebook`、`Twitter`）、邮件与钱包（`Gmail`、`PayPal`）以及 `Google Play` 与 `Google Play Music`。
  2. 当受害者打开上述任一目标应用时，`Acecard` 立即在合法界面正上方投射高仿真的全屏或对话框钓鱼覆盖层（也可由 C2 远程下发指令对任意应用投射伪造窗口）。
  3. 常见主钓鱼覆盖层会伪装成 `Google Play` / `Google Wallet` 弹窗，诱导用户输入信用卡完整信息；针对 `PayPal`、`Viber`、`Gmail`、`Twitter` 等应用则会直接弹出高度还原的登录或手机号绑定表单，在受害者点击“Log in”或“Continue”后回传凭据，并配合拦截双因素认证（2FA）短信。
* **真实诱骗原话 / 界面文案**：

> **【虚假 Google Wallet / Google Play 绑卡弹窗文案（截屏原话）】**
> * `"Add card"`（添加银行卡）
> * `"Enter details about the credit card you want to use with Google Wallet."`（输入您希望在 Google Wallet 中使用的信用卡详细信息。）
> * `"Card number"` / `"Continue"`（卡号 / 继续）
>
> **【虚假 PayPal / Gmail / Twitter / Viber 登录覆盖层文案（截屏原话）】**
> * PayPal 覆盖层：`"Email address"` / `"Password"` / `"Log in"` / `"New to PayPal? Sign Up"`（电子邮箱 / 密码 / 登录 / 首次使用 PayPal？注册）
> * Viber 覆盖层：`"Welcome to Viber"` / `"Please enter your new country code and phone number:"` / `"Continue"`（欢迎使用 Viber / 请输入您的新国家代码和手机号码：/ 继续）
> * Gmail 与社交覆盖层：`"E-mail or login"` / `"Password"` / `"Log in"`（邮箱或登录名 / 密码 / 登录）

![阶段 3 实景（报告原图）：Acecard 针对 Google Wallet、PayPal、Viber、Gmail、Twitter 及多家银行应用投射的伪造覆盖层截屏合集](../../../../assets/report_screenshots/p1_perm/www-hkcert-org-e9cf010e6f_0f8c1c08.png)

#### 阶段 4：诱导拍摄“手持身份证件露脸自拍照”突破实名风控

* **行为序列与强迫交互**：
  1. 根据 McAfee Labs 与 HKCERT 披露的 `Acecard` 新变种，攻击者在套取信用卡信息与双因素验证码之外，进一步弹出分步“身份确认（Identity confirmation）”引导页面。
  2. 界面明确提示当前为第 3 步（共 3 步），并在居中位置放置一名人物手持护照/身份证件贴近面部的示意图及相机拍照按钮（底部“GO BACK”和“SKIP”按钮被刻意淡化弱化）。
  3. 受害者按照向导使用手机前置摄像头拍摄并上传本人手持身份证件的高清自拍照后，黑产即可直接利用该实名生物+证件核验材料通过银行与社交网络的人工实名认证及高风险账号接管风控。
* **真实诱骗原话 / 界面文案**：

> **【虚假实名认证向导界面文案（截屏原话）】**
> * `"Identity confirmation"`（身份确认）
> * `"Step 3 of 3: upload a photo of yourself holding your identity document next to your face."`（第 3 步，共 3 步：上传一张您手持身份证件置于面部旁边的照片。）
> * 底部弱化按钮：`"GO BACK"` / `"SKIP"`（返回 / 跳过）

![阶段 4 实景（报告原图）：Acecard 新变种诱导受害者拍摄上传手持身份证件面部自拍照的第三步确认弹窗界面](../../../../assets/report_screenshots/p1_perm/www-hkcert-org-e9cf010e6f_40e550a1.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The Banking Trojan Acecard: Overlays Demanding Credit Cards and Selfie with ID Document - HKCERT](https://www.hkcert.org/blog/the-banking-trojan-acecard)
  * [Kaspersky Analysis of Acecard Android Banking Trojan Overlay Evolution](https://blog.kaspersky.co.jp/acecard-android-trojan/10475)
