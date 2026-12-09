# [事件] Butewoorse移动勒索木马启动首屏并发强制索取BIND_DEVICE_ADMIN设备管理员与无障碍权限锁机敲诈案

* **攻击类型**：Android 锁机型移动勒索软件（Android-Locker Ransomware） · 仿冒安全/社区应用侧载投递、启动首屏并发强索设备管理员与无障碍双高危权限、无障碍阻断设置页面与全屏赎金锁机敲诈
* **活跃时间与地区**：2021 年 7 月由 Cyble 披露 · 针对印度尼西亚 Android 用户（勒索提示全文、支付指引及货币单位 `Rp.350.000` 均为印尼语）
* **涉事软件与样本**：
  * **伪装应用**：`Butewoorse Hacker`（权限页显示名 `Komunitas Hacking`，无障碍列表图标伪装为 `COVID-19 Tracker` 样式），包名 `com.device.security`
  * **恶意分发 URL**：`hxxps://googgle-playystore-butewoorse-komunitas[.]000webhostapp[.]com/butewoorse_hacker.apk`（仿冒 Google Play Store 域名诱导侧载，源自 Twitter 传播链接）
  * **支付与通联渠道**：Pastebin 支付说明 `hxxps://pastebin[.]com/d0bYqCMc`、PayPal 收款链接 `hxxps://paypal[.]me/lizardsquads?locale.x=id_ID`、Telegram 账号 `@lizardt_squad`、Web Designius
  * **高危权限**：`android.permission.BIND_DEVICE_ADMIN`、`android.permission.BIND_ACCESSIBILITY_SERVICE`、`android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`android.permission.FOREGROUND_SERVICE`、`android.permission.RECEIVE_BOOT_COMPLETED`
  * **样本 SHA-256**：`488ace5b609f5a04530d06c5c5c9efce9dd7fd714f03a533c4fc7d18311ec324`（硬编码解锁 PIN：`0812308208744`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社交平台引流与仿冒 Play 商店域名侧载下载

* **行为序列与强迫交互**：
  1. Cyble 研究团队在日常威胁狩猎中通过一条 Twitter 帖子发现该样本。攻击者借助社会工程学与钓鱼链接诱导用户访问托管于 `000webhostapp` 的仿冒商店 URL（`googgle-playystore-butewoorse-komunitas[.]000webhostapp[.]com/butewoorse_hacker.apk`）。
  2. 受害者被诱导绕过官方商店限制，通过 Android 侧载功能下载并安装伪装为社区/安全工具的 `Butewoorse Hacker`（`com.device.security`）。
* **真实诱骗原话 / 界面文案**：原文未披露社交引流帖与落地下载页的具体引导文案。

#### 阶段 2：冷启动忽略电池优化与高危权限并发强索

* **行为序列与强迫交互**：
  1. 应用首次启动进入 `MainActivity.onCreate()` 时（Android 6.0 / API 23 及以上设备），立即调用 `requestBatteryOptimization()` 发送 `android.settings.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 请求，诱使用户将该应用加入电池优化白名单以确保后台服务不被系统休眠清理。
  2. 紧接着应用不提供任何实质业务功能，直接在启动阶段连续拉起系统“激活设备管理器（`BIND_DEVICE_ADMIN`）”界面与“无障碍服务（`Accessibility` -> `Downloaded services` -> `Komunitas Hacking`）”开启页面，诱导受害者依次授予两大控制权限。
* **真实诱骗原话 / 界面文案**：

> **【Android 系统设备管理器授权界面文案（报告实景截图原文）】**
> * `"Activate device admin app?"`（是否激活设备管理应用？）
> * `"Komunitas Hacking"`
> * `"Activating this admin app will allow the app Butewoorse Hacker to perform the following operations: Lock the screen / Set storage encryption"`（激活此管理应用将允许应用 Butewoorse Hacker 执行以下操作：锁定屏幕 / 设置存储加密）

![阶段 2 实景（报告原图）：左侧为启动即弹出的设备管理员激活页（Komunitas Hacking / Butewoorse Hacker），右侧为跳转至系统无障碍服务列表诱导开启页面](../../../../assets/report_screenshots/p1_perm/cyble-com-4eacac2bd4_210d7b95.png)

![阶段 2 实景（报告原图）：反编译 MainActivity.onCreate 代码显示启动首屏即请求 REQUEST_IGNORE_BATTERY_OPTIMIZATIONS 忽略电池优化权限](../../../../assets/report_screenshots/p1_perm/cyble-com-4eacac2bd4_ce1c99e5.png)

#### 阶段 3：隐藏桌面图标与双权限阻断自救闭环

* **行为序列与强迫交互**：
  1. 获得权限后，木马首先从设备主屏幕移除自身应用图标以隐藏踪迹，并借助 `FOREGROUND_SERVICE` 与 `RECEIVE_BOOT_COMPLETED` 维持开机自启和后台常驻。
  2. 后台服务持续监听设备当前运行与新安装的应用列表：一旦发现受害者尝试打开系统“设置（Settings）”页面撤销设备管理员或卸载应用，木马立即强制弹出勒索锁屏页面将其顶掉。
  3. 同时，若检测到受害者安装了杀毒软件或反恶意程序，木马同样对其实施界面拦截阻断，仅放行极少数白名单应用，彻底封死端内卸载与杀软自救路径。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段除勒索界面外的其他提示文案。

#### 阶段 4：全屏锁死设备与 PayPal 赎金敲诈

* **行为序列与强迫交互**：
  1. 每当用户试图打开任意非白名单应用时，木马即调用锁屏与全屏拦截逻辑接管屏幕，展示印尼语勒索声明（报告呈现其英文译文），谎称用户因访问非法有害内容导致手机被封锁，且所有联系人、图片和存储文件已上传至服务器，若 50 小时内不解锁手机将被永久销毁。
  2. 勒索界面恐吓受害者不要随意试错（输错解锁码达 15 次手机将无法再开机），要求通过指定 Pastebin 页面（`hxxps://pastebin[.]com/d0bYqCMc`）获取 PayPal 付款教程，向 `paypal[.]me/lizardsquads?locale.x=id_ID` 转账 25 美元（`Rp.350.000`），并将付款凭证发送至指定邮箱或 Telegram `@lizardt_squad` 以换取解密密钥（逆向发现 APK 内实际硬编码了一串静态解锁 PIN：`0812308208744`）。
* **真实诱骗原话 / 界面文案**：

> **【全屏锁机勒索声明（Cyble 报告由印尼语原文直译英文）】**
> * `"THIS PHONE IS BLOCKED! Mobile phones are blocked for accessing illegal content, this community has been closed for a long time due to the harmful content in it, for those who access this community, all contact data, images and storage files have been uploaded to the server. The accessor will also be confiscated from running the device’s activities and will be destroyed within 50 hours. means you have to unlock the phone within 50 hours, if it exceeds that time limit, your phone will be dead forever. HOW TO OPEN THE PHONE? The phone can be unlocked by typing the code below correctly. don’t try any code, if you type the wrong code up to 15X, the phone will not turn on again. HERE IS THE ANSWER You pay me 25$ (Rp.350.000) I will give you the Decrypt code. check on Web Designius for payment methods. Contact Email: [email protected] or Telegram: @lizardt_squad to pay and get the code. ONLY THE ABOVE CONTACTS CAN UNLOCK THE DECRYPT KEY"`（这部手机已被封锁！手机因访问非法内容而被封锁，该社区因包含有害内容已被关闭许久，所有访问该社区者的联系人数据、图片和存储文件均已上传至服务器。访问者的设备活动将被没收并在 50 小时内销毁。这意味着你必须在 50 小时内解锁手机，超时手机将永久报废。如何解锁手机？正确输入下方代码即可解锁。不要乱试密码，如果输错达 15 次，手机将无法再开机。解决方法如下：向我支付 25 美元（Rp.350.000），我会给你解密代码。支付方式请查看 Web Designius。联系邮箱或 Telegram：@lizardt_squad 付款并获取代码。只有上述联系人能解锁解密密钥）
>
> **【Pastebin 支付指引（Cyble 报告由印尼语直译英文）】**
> * `"1. create an account at www.paypal[.]com 2. register a paypal account or login if you already have one 3. buy paypal balance if the wallet is empty $0 4. Go to hxxps://paypal[.]me/lizardsquads?locale.x=id_ID and select send 5. send a balance of 25$ 6. After the transaction is complete, send proof of payment to my email or telegram address. 7. Wait until I answer."`（1. 在 www.paypal[.]com 创建账户；2. 注册或登录 PayPal 账户；3. 若钱包余额为 0 美元请充值；4. 前往 hxxps://paypal[.]me/lizardsquads?locale.x=id_ID 并选择转账；5. 发送 25 美元余额；6. 交易完成后将付款凭证发送至我的邮箱或 Telegram 地址；7. 等待我的回复。）

---

### 真实样本静态逆向与代码对抗特征

* **并发权限索取与后台保活**：样本在 `MainActivity.onCreate()` 阶段即检测 `Build.VERSION.SDK_INT >= 23` 并通过 `PowerManager.isIgnoringBatteryOptimizations()` 与 `android.settings.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 诱导豁免电池优化，随后拉起设备管理器激活页与无障碍设置页。
* **非加密型“纯锁机”架构**：尽管声明了设备控制权限，但 Cyble 逆向确认该样本并未请求或实现存储文件加密能力，而是通过设备管理器防卸载、隐藏桌面图标、监听拦截系统设置与安全软件界面、叠加不可绕过的全屏勒索视图来迫使受害者支付赎金；解锁密钥亦未动态下发，而是硬编码为固定 PIN `0812308208744`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Analyzing Butewoorse Ransomware on Mobile Devices Requesting BIND_DEVICE_ADMIN and Accessibility at Startup - Cyble](https://cyble.com/blog/a-deep-dive-analysis-of-butewoorse-ransomware-targeting-mobile-devices)
