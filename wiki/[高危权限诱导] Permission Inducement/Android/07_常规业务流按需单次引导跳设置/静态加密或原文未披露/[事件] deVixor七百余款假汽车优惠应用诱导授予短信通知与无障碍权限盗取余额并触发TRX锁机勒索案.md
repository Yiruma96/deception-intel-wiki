# [事件] deVixor七百余款假汽车优惠应用诱导授予短信通知与无障碍权限盗取余额并触发TRX锁机勒索案

* **攻击类型**：高危权限诱导 · 安卓银行远控木马（Banking RAT）与锁屏勒索（核心战术：钓鱼侧载、凭证窃取、勒索影响）
* **活跃时间与地区**：2025 年 10 月起持续活跃，2026 年 1 月由 Cyble（CRIL）与 Broadcom Symantec 披露 · 伊朗（中东，界面与目标金融机构均为波斯语/伊朗本土） · 累计检出逾 700 个多变种样本；攻击者 Telegram 频道 `@devixor` 拥有 3,208 名订阅者（更新群组 969 名成员），覆盖 26 家伊朗本土银行及支付服务、14 家加密货币交易所。
* **涉事软件与样本**：恶意家族 `deVixor`（Android RAT，含 v1/v2 演进变种，Symantec 检出名 `Android.Reputation.2`、`AppRisk:Generisk`）；仿冒正规汽车经销优惠站点分发恶意 APK，披露 URL 包括 `hxxp://asankhodroo[.]shop`、`hxxp://www[.]asan-khodro.store`、`hxxp://www[.]naftyar.info/naftman.apk`、`hxxp://abfayar[.]info/abfa.apk`、`hxxps://blupod[.]site/blupod.apk`、`hxxps://naftman[.]oghabvip.ir/naftman.apk`、`hxxp://vamino[.]online.infochatgpt.com/vamino.apk`、`hxxps://lllgx[.]site/mm/V6.apk`；运营频道 `@devixor`、控制机器人 `@devixorBOT`；采用 Firebase 下发指令与独立加密 C&C 服务器回传数据的双通道架构；高危权限涉及短信、通讯录、本地文件、全设备通知捕获及无障碍服务（`AccessibilityService`）；原文未公开具体 SHA-256 哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒车企优惠站点引流与侧载安装

* **行为序列与强迫交互**：
  1. 攻击者以 Telegram 频道（`@devixor`）与机器人（`@devixorBOT`）长期运营并迭代 deVixor 平台，为每个分发的恶意 APK 分配独立 Bot ID（运营方称作“Port”，持久化存储于本地 `port.json`），实现规模化设备追踪与控制。
  2. 批量架设仿冒伊朗合法汽车销售企业的钓鱼门户（如 `asankhodroo[.]shop`、`asan-khodro.store`），以大幅购车折扣诱导意向买家下载并侧载安装恶意 APK。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 仿冒合法汽车销售企业的钓鱼网站以大幅低价购车优惠为诱饵，诱骗访问者下载并安装恶意 APK。

![阶段 1 实景（报告原图）：攻击者在 Telegram 频道 @devixor 发布的 deVixor Remote Control 1.0 版本上线公告与运营渠道信息](../../../../assets/report_screenshots/p1_perm/cyble-com-64c8f21bf4_6850af74.png)

#### 阶段 2：端内高危权限诱导与隐蔽驻留

* **行为序列与强迫交互**：
  1. 恶意 APK 安装启动后，连续弹出系统授权请求，诱导受害者授予短信、通讯录与文件访问权限；后续变种进一步诱导启用 Android 无障碍服务（`AccessibilityService`）及设备通知捕获权限。
  2. 获权后，木马可根据远程指令隐藏自身应用图标或切换外观伪装为 YouTube，并依托无障碍能力阻挠用户卸载与干扰 Google Play Protect 防护。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：双通道远控与短信/覆盖层凭证窃取

* **行为序列与强迫交互**：
  1. 权限就绪后建立双服务器通信：通过 Firebase 通道接收操作员指令，并解密内置 C&C 地址回传窃密数据。
  2. 扫描设备收件箱（单次最高遍历 5,000 条短信），结合发件人特征与正则提取银行卡号、账户余额，以及 26 家伊朗本土银行（如 Bank Melli Iran、Bank Mellat、BluBank 等）与 14 家加密交易所（如 Binance、CoinEx、Ramzinex 等）的短信与 OTP 验证码。
  3. 推送伪造银行通知或银行安全警告覆盖层（Bank Warning），诱骗受害者点击并加载内嵌合法银行页面的 WebView，借助前端注入窃取登录账号与密码，同时通过无障碍持续记录击键与设备通知。
* **真实诱骗原话 / 界面文案**：

> **【假冒央行银行警告覆盖层文案（源自报告图 3）】**
> * `"اطلاعیه از سمت بانک مرکزی"`（中央银行通知）
> * `"نام کاربری یا کد ملی"`（用户名或国民身份证号）
>
> **【原文转述话术】**
> * 通过伪造银行通知与安全警告覆盖页，迫使受害者在恶意覆盖界面或内嵌 WebView 中输入网银登录凭据。

#### 阶段 4：远程触发锁机勒索与 TRX 赎金收割

* **行为序列与强迫交互**：
  1. 操作员可随时远程激活内置勒索模块，下发定制勒索文案、TRON（TRX）钱包地址与赎金数额，并写入本地 `LockTouch.json` 以在设备重启后持续保持锁定状态。
  2. 木马依托无障碍与顶层窗口能力锁死屏幕触摸交互，展示全屏勒索界面索要 50 TRX 加密货币赎金，同时向 C&C 回传设备标识与勒索状态以便追踪付款情况。
* **真实诱骗原话 / 界面文案**：

> **【恶意锁屏勒索界面原话（源自报告正文与图 3）】**
> * `"Your device is locked. Deposit to unlock"`（你的设备已被锁定，请充值解锁；实景图波斯语标题为 `"دستگاه قفل شده"` / `"Device Locked"`，要求向 TRC20 地址支付 `"50.00 TRX"`）

![阶段 4 实景（报告原图）：deVixor Telegram 群组展示的无障碍键盘记录（左）、假冒央行银行警告覆盖层（中）与 50 TRX 锁屏勒索界面（右）](../../../../assets/report_screenshots/p1_perm/cyble-com-64c8f21bf4_d279150b.png)

---

### 真实样本静态逆向与代码对抗特征

* **双通道通信与本地配置持久化**：样本将单机追踪标识保存在 `port.json`，将勒索锁定参数持久化至 `LockTouch.json` 以实现跨重启维持；指令接收与数据回传分离，分别依托 Firebase 服务与解密后的 HTTPS C&C 端点完成，并对采集数据压缩打包后外传。
* **复合金融窃密架构**：融合面向特定银行与加密平台的短信正则解析、内嵌 WebView 登录表单前端凭证捕获、通知内容采集以及无障碍击键日志记录，形成覆盖余额侦察、OTP 截获与明文口令盗取的多通道窃密链路。
* **保活与防御规避概念**：通过开机广播与前台服务维持后台存活，支持动态图标隐藏或伪装为 YouTube，并滥用无障碍服务阻止应用卸载与绕过 Google Play Protect；防御重点在于阻断侧载应用获取无障碍与批量短信访问权，并对异常全屏覆盖与 WebView 金融注入实施运行时拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [deVixor: Evolving Android Banking RAT & Ransomware (700+ Samples) Targeting Automotive Buyers - Cyble](https://cyble.com/blog/devixor-android-banking-rat-ransomware-iran)
  * [Protection Bulletin: deVixor Android Banking & TRX Ransomware Malware - Broadcom Symantec](https://www.broadcom.com/support/security-center/protection-bulletin/devixor-android-malware)
