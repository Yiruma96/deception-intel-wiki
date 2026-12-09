# [事件] RewardSteal假冒印度主流银行信用卡积分兑换客户端诱导授予短信权限窃取OTP盗刷案

* **攻击类型**：移动银行木马社工侧载与短信高危权限诱导（Mobile Banking Trojan / SMS Permission Abuse）
* **活跃时间与地区**：2023 年 11 月 20 日（Microsoft 威胁情报披露持续活跃战役） · 印度 · 波及范围：通过 WhatsApp 与 Telegram 面向印度商业银行、政务及公用事业客户大规模群发恶意 APK（此前同类活动曾以积分兑现链接诱导，本轮已转向直接投递 APK 安装包）
* **涉事软件与样本**：伪装印度多家主流银行官方 KYC / 银行客户端（安装包示例 `[redacted]-BANK.apk`，4.8 MB）；检测命名涵盖 `Trojan:AndroidOS/RewardSteal.S`、`Trojan:AndroidOS/RewardSteal.I`、`Trojan:AndroidOS/Banker.U` 与 `TrojanSpy:AndroidOS/SpyBanker.Y`；代表包名 `djhgsfjhfdgf[.]gjhdgsfsjde[.]myappl876786ication`；高危权限 `Receive_SMS`、`Send_SMS`；C2 地址 `https[:]//biogenetic-flake[.]000webhostapp[.]com/`（含 `/add.php`、`/save_sms.php`）及硬编码攻击者手机号；披露样本 SHA-256：`6812a82edcb49131a990acd88ed5f6d73da9f536b60ee751184f27265ea769ee`（Banker.U）、`34cdc6ef199b4c50ee80eb0efce13a63a9a0e6bee9c23610456e913bf78272a8`（SpyBanker.Y）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社工消息触达与直接投递恶意 APK

* **行为序列与强迫交互**：
  1. 攻击者冒充印度本地商业银行、政府服务或公用事业机构，借助 WhatsApp 与 Telegram 向受害者群发紧急通知，并直接附带仿冒银行命名的恶意 APK 文件（由早期发钓鱼链接演进为直接转发 APK）。
  2. **案例一（仿冒银行 KYC 更新，`Banker.U`）**：陌生 `+91` 号码在 WhatsApp 发送印有红色「PANCARD EXPIRED」字样的通告图，声称账户当日将被冻结，催促立即打开附件 `[redacted]-BANK.apk` 完成 PAN 卡更新。
  3. **案例二（仿冒银行支付卡窃密，`SpyBanker.Y`）**：以同类社工消息诱导受害者侧载仿冒银行应用，目标直指信用卡与个人身份信息。
* **真实诱骗原话 / 界面文案**：

> **【WhatsApp 仿冒银行 PAN 卡过期冻结通告（案例一）】**
> * `"PANCARD EXPIRED — Dear Customer, Your [redacted] BANK Account will be Blocked Today please update your PANCARD immediately open [redacted]-Bank.apk for update your PANCARD. Thank You."`（PAN 卡已过期——尊敬的客户，您的 [已脱敏] 银行账户将于今日被冻结，请立即打开 [已脱敏]-Bank.apk 更新您的 PAN 卡。谢谢。）

![阶段 1 实景（报告原图）：WhatsApp 陌生号码发送的假冒银行 PAN 卡过期通告及直接附带的恶意 APK 文件](../../../../assets/report_screenshots/p1_perm/www-microsoft-com-d41114db52_fde94d9a.png)

#### 阶段 2：诱导开启未知来源并完成仿冒应用侧载

* **行为序列与强迫交互**：
  1. 受害者点击聊天中转发的 APK 文件，在设备开启「安装未知应用」（Install unknown apps）权限后绕过 Google Play 官方商店完成侧载。
  2. 安装完成后，恶意程序在应用桌面呈现与印度正规商业银行高度一致的官方图标与品牌伪装，降低受害者戒备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内索取短信权限与分层表单套取金融凭据

* **行为序列与强迫交互**：
  1. **案例一（`Banker.U`）**：首次启动即弹窗索取 `Receive_SMS` 与 `Send_SMS` 运行时危险权限；获批后依次呈现多屏仿冒网银 KYC 界面，逐步要求输入手机号、ATM PIN 码与 PAN 卡信息；随后弹出仿冒借记卡背面两位数字网格（印度银行常用 MFA 校验形式）页面，点击认证后谎称校验并继续索取银行账号及账户登录凭据。
  2. **案例二（`SpyBanker.Y`）**：启动首屏同样优先索取短信权限；获批后第一页收集姓名、电子邮箱、手机号与出生日期，第二页收集 16 位信用卡号、CVV 安全码与卡片有效期。部分关联变体还进一步采集 Aadhar 号码、常住地址、邮编与收入信息。
* **真实诱骗原话 / 界面文案**：

> **【仿冒银行 KYC 首屏欢迎语与提交提示（案例一）】**
> * `"Welcome to [redacted] Bank fast & Secure Online KYC App"`（欢迎使用 [已脱敏] 银行快速安全在线 KYC 应用）
> * `"Data added successfully"`（数据添加成功）
>
> **【原文转述话术（案例一提交后滞留指令）】**
> * 应用在收齐账户信息后显示提示，声称正在核验资料以更新 KYC，并要求用户等待 30 分钟且切勿删除或卸载该应用。

#### 阶段 4：隐藏桌面图标、拦截转发 OTP 与资金收割

* **行为序列与强迫交互**：
  1. 在受害者按提示等待「30 分钟 KYC 核验」期间，恶意应用主动隐藏主屏幕应用图标并转入后台持续驻留，阻碍受害者察觉与卸载。
  2. 攻击者利用已套取的网银账密、ATM PIN、借记卡网格或信用卡 CVV 发起未授权金融交易；受害者手机收到的银行一次性验证码（OTP）短信随即被后台静默截获并转发，绕过多因素认证完成盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **清单与危险权限滥用**：逆向样本（`djhgsfjhfdgf[.]gjhdgsfsjde[.]myappl876786ication`）显示，其在 `AndroidManifest.xml` 仅聚焦申请两项核心危险权限——`Receive_SMS`（拦截入站短信以窃取 OTP）与 `Send_SMS`（主动向外发送短信），配合混淆随机字符串命名的包名与入口 Activity（`M1a2i3n4A5c6t7i8v9i0t0y987654321`）降低静态识别度。
* **双通道外传机制**：用户在各仿冒表单提交的凭据以及截获的入站短信，既会封装后通过 HTTP/HTTPS 回传至攻击者托管于免费建站服务的 C2 接口（`add.php`、`save_sms.php`），也会同步经短信通道外发至代码内硬编码的攻击者手机号，形成网络与短信双保险窃密链路。
* **驻留与隐蔽设计**：完成最后一轮账密采集后调用图标隐藏能力使程序从桌面消失，结合「等待 30 分钟勿卸载」的界面滞留话术，为攻击者争取利用实时 OTP 完成资金转移的时间窗口。核心防御方向在于禁用非官方渠道侧载（关闭「安装未知应用」）、审慎管控金融仿冒应用的短信读写与外发权限。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Social engineering attacks lure Indian users to install RewardSteal Android banking trojans](https://www.microsoft.com/en-us/security/blog/2023/11/20/social-engineering-attacks-lure-indian-users-to-install-android-banking-trojans)
