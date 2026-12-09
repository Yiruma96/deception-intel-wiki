# [事件] Android移动银行木马界面覆盖与短信2FA拦截机制剖析（NowSecure）

* **攻击类型**：移动银行木马（Mobile Banking Trojan · 高仿界面覆盖欺诈 UI Deception / App Overlay + 短信 2FA 拦截 + 本地不安全存储与 `ContentProvider` 滥用）
* **活跃时间与地区**：2017-06-08（NowSecure 发布 CTO David Weinstein 深度技术访谈，结合 2017 年 5 月俄罗斯当局破获的强制手机发起银行转账木马团伙案件、2017 年 5 月安全研究员在 Google Play 发现的官方商店 Bankbot 木马事件，以及针对银行短信验证码实施拦截的 “Cron 帮派 / Cron gang” 案件） · 俄罗斯及全球移动端金融服务生态
* **涉事软件与样本**：涉案恶意家族与活动：Google Play Bankbot Trojan（混入 Google Play 官方商店的 Android 银行木马）、Cron gang 移动银行木马（具备银行短信拦截能力）、俄罗斯涉案 Android 银行木马（可迫使受害者手机自动发起银行账户转账）；受利用系统与接口面：Android 悬浮窗/界面覆盖机制（App Overlay）、短信读取权限（SMS 2FA 拦截）、全局可读文件（world-readable files，如未加隔离保护的 SQLite 数据库）、共享存储（shared storage，含配置文件与媒体文件解析溢出攻击面）、未受保护的公开 `ContentProvider` 与本地进程间通信（IPC / SQL 注入）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装合法应用多渠道分发与驻留

* **行为序列与强迫交互**：
  1. 攻击者将银行木马伪装成合法日常应用（如各类常用工具），通过第三方应用商店上架或利用网络钓鱼活动诱导目标银行客户下载安装。
  2. 在部分案例中（如 2017 年 5 月披露的 Google Play Bankbot 事件），银行木马甚至绕过审核机制直接混入 Google Play 官方应用商店，降低用户下载安装时的戒心。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 犯罪分子将木马程序包装成第三方应用商店中的合法应用，或通过钓鱼活动诱骗用户主动下载安装（"Criminals can fool users into downloading a Trojan by dressing it up to appear like a legitimate app published on a third-party app store, or via phishing campaigns."）。

#### 阶段 2：银行应用启动感知与高仿登录界面覆盖（UI Deception）

* **行为序列与强迫交互**：
  1. 受害者在已被感染的 Android 设备上打开正规手机银行 App 时，木马感知运行状态并在真实银行应用界面上方强行叠加一层伪造屏幕（App Overlay）。
  2. 该伪造界面高度仿冒目标银行 App 的视觉风格、交互逻辑与登录提示框，利用用户的既有操作习惯使受害者误以为正在与官方银行应用交互，从而在假界面中主动输入银行账号、密码或账户变更凭据并回传给木马作者。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 当受害者打开手机银行应用时，木马直接在真实银行界面上方投送与银行 UI 高度一致的仿冒界面与逼真登录提示框，诱使受害者误入圈套并交出银行用户名与登录密码（"a Trojan can overlay a bogus screen that imitates that banking app’s UI over the top of the actual banking app’s UI... tricking users into giving away their usernames and passwords by presenting a very realistic looking login prompt."）。

#### 阶段 3：并发探测本地暴露数据与共享存储攻击面

* **行为序列与强迫交互**：
  1. 除通过界面欺诈直接套取主凭据外，已安装在设备上的恶意软件即便不具备系统最高权限，也会进一步尝试对手机银行 App 发起本地接口攻击。
  2. 若银行应用将缓存请求、用户名等敏感信息写入全局可读的 SQLite 数据库或普通文件（world-readable files），设备上的恶意应用即可直接读取并外传。
  3. 若银行应用将配置数据保存在 Android 共享存储区（shared storage），恶意应用可篡改该共享文件（例如构造畸形媒体文件数据），在银行应用下次读取解析时导致逻辑错误甚至触发缓冲区/堆溢出（buffer/heap overflow）以争取代码执行能力。
  4. 恶意应用还会扫描并滥用银行 App 对外暴露且缺乏严格访问控制的 `ContentProvider`、IPC 接口或 SQL 注入缺陷，直接从本地抽取业务数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：静默截获短信 2FA 验证码与自动化盗转资金

* **行为序列与强迫交互**：
  1. 取得受害者银行账号密码后，攻击者远程登录受害者账户发起资金转账或修改账户注册信息，触发银行向受害者手机下发基于短信的双因素认证（SMS 2FA）一次性口令。
  2. 一旦木马在设备上已获取相应的短信读取等敏感权限（如 “Cron gang” 团伙与俄罗斯涉案银行木马），便会在后台直接截获银行发送的短信验证码，使原本作为“最后一道防线”的短信 2FA 形同虚设，最终配合自动指令完成未授权银行转账盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [NowSecure (2017-06-08) — Mobile Banking Trojans: What Can Financial Institutions Do?](https://www.nowsecure.com/blog/2017/06/08/mobile-banking-trojans-what-can-financial-institutions-do)
