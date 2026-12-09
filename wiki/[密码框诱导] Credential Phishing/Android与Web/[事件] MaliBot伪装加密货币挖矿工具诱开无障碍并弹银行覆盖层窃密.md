# [事件] MaliBot伪装加密货币挖矿工具诱开无障碍并弹银行覆盖层窃密

* **攻击类型**：密码框诱导（Android 银行/Google 账户全屏 WebView 覆盖层窃密 + 无障碍服务滥用与双因素绕过）
* **活跃时间与地区**：2022 年 6 月披露（其 C2 服务器 IP 自 2020 年 6 月起曾关联其他短信钓鱼与 Sality 分发活动）· 主要瞄准西班牙和意大利网上银行客户，同时具备面向全球 Android 用户的凭证、Cookie、MFA 验证码与加密钱包窃取能力
* **涉事软件与样本**：
  * **恶意家族**：`MaliBot`（基于 `SOVA` 银行木马深度改造，更换 C2、目标列表、域名与 Tencent 加壳方案）
  * **伪装应用名与形态**：虚构加密货币挖矿工具 `Mining X`、仿冒 Google Play 百万级下载量加密行情应用 `TheCryptoApp`（`The CryptoApp`），偶见伪装为 `MySocialSecurity`、`Chrome`；本地实测样本伪装为 `Amazon App`（包名 `com.slhytrowb.wfxaicaiw`，桌面夹带 `Launcher3` / `PixelLauncher` 声明，外层套用卡车停车游戏存根 `com.car.parking.master.puzzle.truck.games.k`）
  * **核心 C2 与后端地址**：C2 服务器位于俄罗斯（HTTP 远程控制通信使用硬编码 IP 的 1080 端口）；本地实测样本外连 `https://socrersutagans[.]site/?botid=53bde5863d22b0ea&page=accessibility...`
  * **关键权限与组件**：申请 `BIND_ACCESSIBILITY_SERVICE`、默认桌面启动器（`HOME` Category）、`SYSTEM_ALERT_WINDOW`、`SEND_SMS`、`RECEIVE_SMS`、`QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES` 等高危权限；注册 4 个后台服务（`Background Service`、`Notify Service`、`Accessibility Service`、`Screen Capture service`）与 4 个广播接收器（`SMS Receiver`、`Boot Receiver`、`Call Receiver`、`Alarm receiver`）
  * **本地实测样本**：SHA-256 `3eb7efa71648ae819f1bff89399717805129487081e8261dd65bf596f2467054`（`5,403,087` 字节 · 样本总库 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/MaliBot_3eb7efa71648ae81.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：钓鱼站点 User-Agent 精准分流与短信钓鱼（Smishing）引流

* **行为序列与强迫交互**：
  1. **网页端 User-Agent 分流投递**：攻击者搭建 `Mining X` 与 `TheCryptoApp` 主题钓鱼网站。在 `TheCryptoApp` 活动中，页面脚本通过 `MobileDetect(window.navigator.userAgent)` 检测访客设备类型：仅当 `md.os() === "AndroidOS"` 时将下载按钮指向恶意 APK，其余设备则重定向至 Google Play 官方正版 `TheCryptoApp` 以规避安全监测；在 `Mining X` 活动中（Google Play 并无同名正版应用），钓鱼页直接展示二维码诱导扫码下载 APK。
  2. **感染设备二次短信裂变**：已被感染的手机会监听来自 C2 的 `"sendsms"` 指令（附带目标手机号列表与短信文本），在确认拥有 `SEND_SMS` 权限后，通过 `BaseExtensionsKt.sendSms` 向列表内所有联系人批量发送携带钓鱼链接的短信，快速扩大传播面。
* **真实诱骗原话 / 界面文案**：原文未披露钓鱼短信与着陆页逐字宣传文本（报告仅披露其以 `Mining X` 挖矿与 `TheCryptoApp` 行情应用为伪装诱饵）。

![阶段 1 实景（报告原图）：MaliBot 钓鱼站点前端 JavaScript 代码，通过 MobileDetect 识别 User-Agent 仅对 AndroidOS 下发恶意 APK](../../assets/report_screenshots/p2_cred/www-f5-com-5824f3488b_896b4f3a.png)

#### 阶段 2：侧载安装与诱骗开启无障碍及默认桌面权限

* **行为序列与强迫交互**：
  1. 受害者侧载并启动 APK 后（部分变种采用 Tencent 加壳保护，运行时从 assets 解密 Dex 并通过 MultiDex 动态加载），木马先向 C2 注册设备信息（IP、AndroidID、机型、语言、已安装应用列表、屏幕与锁屏状态及自身权限状态）。
  2. **无障碍持续诱导**：`Notify Service` 持续检测无障碍权限状态；若未开启，则推送常驻通知并将受害者强制跳转至系统“设置 → 无障碍”页面，以「Android 无障碍问题扫描服务」或「Update settings / Enable accessibility access」等话术诱导用户授权。
  3. **默认桌面接管与防卸载自保**：在本地实测 `Amazon App`（`3eb7efa7`）样本中，应用声明 `PixelLauncher` 为 `HOME` 桌面入口并弹出系统主页选择器（`"Use Pixel Launcher as Home"`），诱导设为默认桌面；每次返回桌面或唤醒屏幕时即重新拉起后台服务防止被系统清理。一旦获得无障碍权限，木马通过监测屏幕文本自动点击“返回键”，阻断用户撤销权限或卸载应用。
* **真实诱骗原话 / 界面文案**：

> **【权限引导与系统主页接管弹窗（本地样本实测提取与 UTG 实景）】**
> * 无障碍引导页参数：`https://socrersutagans[.]site/?botid=53bde5863d22b0ea&page=accessibility...`（提示 `"Update settings"` / `"Enable accessibility access"`，自述为“Android 无障碍问题扫描服务”）
> * 系统桌面选择器提示：`"Use Pixel Launcher as Home"`（“使用 Pixel Launcher 作为主屏幕”，列表内含伪装的 `"Amazon App"`）

![阶段 2 实景（本机实拍）：本地 MaliBot 样本（SHA-256 前缀 3eb7efa71648）真机 UTG 轨迹，展示加载远端无障碍引导页、弹出默认桌面选择器及伪装 Amazon App 图标](../../assets/samples/android/3eb7efa71648_utg_storyboard.png)

#### 阶段 3：屏蔽返回键的全屏网银与 Google 登录覆盖层窃密

* **行为序列与强迫交互**：
  1. **目标网银 WebView 覆盖层劫持**：木马注册设备时上传已安装应用列表，C2 据此通过 `"injectlist"` 指令下发匹配的西班牙与意大利金融机构 HTML 覆盖层链接；当无障碍服务监测到目标银行 App 切入前台时，立即拉起全屏 `WebView` 展示与原版网银高度一致的登录页面窃取账户凭证。
  2. **强制 Google 登录框（禁用返回键）与重定向 Cookie 收割**：当受害者打开 `com.android.vending`（Play 商店）、`com.google.android.gm`（Gmail）、`com.google.android.apps.maps`、`com.google.android.youtube`、`com.google.android.apps.photos`、`com.google.android.apps.docs`、`com.google.android.apps.youtube.music` 或 `com.google.android.music` 时，MaliBot 强制弹出 Google 登录 `WebView` 并**屏蔽系统返回键退出**，迫使受害者完成登录。
  3. 木马借助 `shouldInterceptRequest` 监听登录的四个 URL 阶段（`accounts.google[.]com/signin/v2/identifier` → `_/lookup/accountlookup` → `_/signin/challenge` → `myaccount.google[.]com`），利用无障碍 API 抓取输入的邮箱与密码，并在上传 C2 前在 `WebView` 内静默重定向至 Gmail、Google Pay 与 Google Passwords 以窃取全部会话 Cookie 及已保存密码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（F5 Labs 报告对强制 Google 覆盖层与银行覆盖层的描述）】**
> * 当受害者打开指定 Google 应用时，MaliBot 会强行弹出高仿 Google 登录页面的 `WebView`，且屏蔽系统返回键导致用户无法退出，被迫完成登录。
> * 当受害者打开目标西班牙或意大利银行应用时，弹出外观与原应用完全一致的 HTML 登录覆盖层。

#### 阶段 4：双因素认证绕过、加密钱包助记词窃取与 VNC 远程盗刷

* **行为序列与强迫交互**：
  1. **Google 两步验证（2-Step Verification）自动旁路**：攻击者使用窃得的凭据在 C2 侧登录受害者 Google 账户触发手机端登录确认弹窗；MaliBot 通过无障碍 API 识别该确认界面并自动点击 `"Yes"`，随后从 C2 读取攻击者端显示的匹配数字并在受害者屏幕上点击对应数字按钮，静默完成两步验证放行。
  2. **动态验证码与短信拦截**：收到 C2 `"2factor"` 指令时，木马自动打开 Google Authenticator，利用正则表达式 `XXX XXX`（6 位数字动态码）扫描屏幕文本回传 C2；同时通过继承自 `BroadcastReceiver` 的短信接收器调用 `Telephony.Sms.Intents.getMessagesFromIntent` 截获全部银行/平台短信验证码。
  3. **加密货币钱包余额与助记词收割**：针对 **Binance**（币安），木马利用无障碍服务自动点击进入资产页面提取 `Total Balance`（若遇登录窗则向 C2 上报未授权状态）；针对 **Trust Wallet**，则自动点击导航至助记词页面，提取全部 `Seed Phrases`（并剥离词旁编号数字）连同余额一并回传 C2。
  4. **VNC 类远程操控与增值短信扣费**：基于无障碍 API 与 `Screen Capture service`，木马向硬编码 IP 的 HTTP `1080` 端口暴露 VNC 远控能力，支持 `back`、`home`、`lock`、`recents`、`click(x,y)`、`long press`、`swipe`、`scroll`、`show/hide overlay`、`take screenshot`、`paste`、`clear text`、`start an app`、`upload app list` 等指令直接接管设备操作；亦可通过 `"sendsms"` 发送高额付费短信（Premium SMS）套利。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的额外话术（主要通过后台无障碍自动化点击与屏幕抓取完成窃密）。

![阶段 4 实景（报告原图）：MaliBot 反编译代码片段，展示接收 C2 下发 sendsms 指令后调用 BaseExtensionsKt.sendSms 群发钓鱼/扣费短信的逻辑](../../assets/report_screenshots/p2_cred/www-f5-com-5824f3488b_6235578f.png)

---

### 真实样本静态逆向与代码对抗特征

* **网页端基于 User-Agent 的 Android 定向投毒 JS（F5 Labs 披露）**：
  ```javascript
  var md = new MobileDetect(window.navigator.userAgent);
  $(function () {
      if (md.os() === "iOS") {
          $(".nhs-hero-apple-link").show().attr("href", ios_link);
      } else if (md.os() === "AndroidOS") {
          $(".d_app").show().attr("href", android_link);
          $(".nhs-hero-android-link").show().attr("href", android_link);
      } else {
          $(".nhs-hero-apple-link").show().attr("href", ios_link);
          $(".d_app").find('img').attr("src", android_icon);
          $(".d_app").show().attr("href", android_link_alt);
      }
  });
  ```
* **C2 指令分发 `sendsms` 代码逻辑（F5 Labs 反编译源码）**：
  ```java
  case 1979932881: {
      if (cmd.equals("sendsms")) {
          BackgroundService ctx = BackgroundService.this;
          String phoneNumbers = cmd_response.getNumber();
          if (phoneNumbers == null) {
              phoneNumbers = "";
          }
          String message = cmd_response.getText();
          if (message == null) {
              message = "-";
          }
          BaseExtensionsKt.sendSms(ctx, phoneNumbers, message, cmd_response.getCount());
      }
      break;
  }
  ```
* **核心监控清单与反分析特征**：
  * **监控的 Google 应用包名列表**：`com.android.vending`、`com.google.android.apps.maps`、`com.google.android.gm`、`com.google.android.youtube`、`com.google.android.apps.photos`、`com.google.android.apps.docs`、`com.google.android.apps.youtube.music`、`com.google.android.music`。
  * **抗分析与隐藏特性**：部分变种使用 Tencent 加壳并在运行期通过 MultiDex 动态解密加载；继承 SOVA 源码的未启用模块中还包含模拟器环境检测（比对硬编码设备属性）以及从应用抽屉隐藏图标的函数。
  * **本地实测样本（`3eb7efa71648ae819f1bff89399717805129487081e8261dd65bf596f2467054`）静态特征**：
    * 无商用加壳特征的 1 个完整未加壳 DEX（`6,634,476` 字节），APK 总大小 `5,403,087` 字节，内含 `2` 份 HTML/JS 资产，外层套用 `com.car.parking.master.puzzle.truck.games.k` 卡车游戏存根。
    * `AndroidManifest.xml` 明文声明 25 项权限，直接命中 `BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`，并将 `PixelLauncher` 声明为 `HOME` 桌面接管入口（同时混入 `Launcher3` 资源及无关视频应用素材）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F5 Labs: Investigates MaliBot Banking Trojan](https://www.f5.com/labs/articles/f5-labs-investigates-malibot)
* **真实下载样本**：
  * `MaliBot`（`Amazon App` · 来源池: `local_android_pool`）| 完整 SHA-256: `3eb7efa71648ae819f1bff89399717805129487081e8261dd65bf596f2467054` | 本地路径: `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/MaliBot_3eb7efa71648ae81.apk`
