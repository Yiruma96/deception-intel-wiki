# [事件] Cleafy Labs深度拆解TeaBot欧洲银行木马（2021-2026基线）：强弹覆盖逼开无障碍、关闭Play Protect与窃取2FA链

* **攻击类型**：高危权限诱导与无障碍接管（利用悬浮窗持续强弹逼迫授予无障碍服务，自动化放行电池优化白名单与关闭 Google Play Protect，实施覆盖层钓鱼、2FA 窃取与实时录屏真机账户接管 ATO）
* **活跃时间与地区**：2021 年 1 月初首次发现，2021 年 3 月底新增意大利银行注入载荷，2021 年 5 月初新增比利时与荷兰银行注入载荷，2021 年 5 月 31 日由 Cleafy Labs 公开披露（后亦以 `Anatsa` 名称被持续追踪） · 欧洲多国（西班牙、意大利、德国、法国、荷兰、比利时及英语市场） · 共提取超过 60 家目标银行应用，支持西/英/意/德/法/荷 6 种语言界面
* **涉事软件与样本**：
  * **伪装应用名称**：早期使用 `TeaTV`，后陆续改换为 `VLC MediaPlayer`、`Mobdro`、`DHL`、`UPS`、`bpost`（与 Flubot/Cabassous 银行木马同类快递/影音诱饵）
  * **恶意家族**：TeaBot（又称 Anatsa）
  * **Android 包名与核心组件**：示例包名 `trouble.canyon.van`（应用标签 `VLC MediaPlayer`，`Application` 类 `trouble.canyon.van.TEuUmSgPuOrXqCrToEiUfJsBlSb`）；无障碍服务类 `cabbage.grace.solid.andaowidnAI0bdnaw`（配置文件 `@xml/acsakpoaskopaj`）
  * **样本 SHA-256**：`89e5746d0903777ef68582733c777b9ee53c42dc4d64187398e1131cccfc0599`、`7f5b870ed1f286d8a08a1860d38ef4966d4e9754b2d42bf41d7511e1856cc990`
  * **C2 服务器与加密**：`185.215.113[.]31`、`kopozkapalo[.]xyz`、`sepoloskotop[.]xyz`、`178.32.130[.]170`；部分通信采用固定密钥 `"66"` 的 XOR 加密
  * **高危权限**：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SEND_SMS`、`READ_SMS`、`WRITE_SMS`、`RECEIVE_SMS`、`RECEIVE_MMS`、`QUERY_ALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`MODIFY_AUDIO_SETTINGS`、`USE_BIOMETRIC`、`REQUEST_PASSWORD_COMPLEXITY`、`USE_FULL_SCREEN_INTENT`、`GET_ACCOUNTS`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：热门影音与快递应用伪装投放及环境侦察

* **行为序列与强迫交互**：
  1. 攻击者将 TeaBot 安装包伪装为 `TeaTV`、`VLC MediaPlayer`、`Mobdro` 或 `DHL`、`UPS`、`bpost` 等常见流媒体与物流快递应用，诱使用户下载安装。
  2. 初始 APK 作为轻量 Dropper 运行，在本地动态加载藏有全部核心恶意逻辑的第二阶段 `.dex` 载荷；同时将自身安装为可长期后台驻留的 Android Service，并在安装阶段即开始与 C2 后台通信。
  3. 木马向 `[C2-URL]/api/getbotinjects` 发送未加密的 JSON 格式已安装应用包名清单，以识别受害者设备中是否安装目标银行应用，并按需拉取对应的覆盖层（Overlay）HTML 注入载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段下载引导页具体话术文本，仅确认应用伪装名称为 `TeaTV`、`VLC MediaPlayer`、`Mobdro`、`DHL`、`UPS` 及 `bpost`。

![阶段 1 实景（报告原图）：TeaBot 跨波次演进使用的四个核心伪装应用图标与名称（TeaTV、VLC MediaPlayer、DHL、UPS）](../../../../assets/report_screenshots/p1_perm/www-cleafy-com-904f48a223_6f1f8afc.png)

#### 阶段 2：置顶悬浮窗强弹逼迫授予三大无障碍权限

* **行为序列与强迫交互**：
  1. 在安装引导阶段，TeaBot 滥用 `SYSTEM_ALERT_WINDOW` 权限在所有其他应用之上持续弹出强制置顶覆盖窗口，阻断正常使用并逼迫受害者点击进入系统无障碍设置页。
  2. 诱导用户为恶意服务（如 `cabbage.grace.solid.andaowidnAI0bdnaw`）开启 Android 无障碍服务（Accessibility Services），从而一次性获得「Observe your actions（观察您的操作）」、「Retrieve window content（检索窗口内容）」以及「Perform arbitrary gestures（执行任意手势）」三项核心能力。
* **真实诱骗原话 / 界面文案**：

> **【无障碍权限请求核心子权限标签】**
> * `"Observe your actions"`（“观察您的操作”——用于拦截与监控用户交互行为）
> * `"Retrieve window content"`（“检索窗口内容”——用于读取登录凭据、短信及认证器 2FA 验证码）
> * `"Perform arbitrary gestures"`（“执行任意手势”——用于自动点击批准后续系统权限弹窗）

#### 阶段 3：自动化自授权保活、致盲 Google Play Protect 与隐匿图标

* **行为序列与强迫交互**：
  1. 一旦无障碍权限获批，TeaBot 立即利用「执行任意手势」与无障碍点击能力，在安装收尾瞬间自动点击通过 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`（忽略电池优化）权限弹窗以获取后台持久保活能力。
  2. 随后自动执行关闭 Google Play Protect（Google Protect）防线操作，防止系统安全扫描查杀；并调用 `MODIFY_AUDIO_SETTINGS` 或 `mute_phone` 指令将设备静音。
  3. 完成核心授权后，恶意应用立即从设备桌面移除自身应用图标，转入纯粹的后台 Service 隐身运行，同时借助 `QUERY_ALL_PACKAGES` 等能力持续等待 C2 指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外诱骗文案，该阶段权限放行与防线关闭均由木马借无障碍手势自动完成。

#### 阶段 4：覆盖层钓鱼、Google Authenticator 2FA 窃取与实时投屏真机接管（ATO）

* **行为序列与强迫交互**：
  1. 当目标银行应用（覆盖逾 60 家欧洲银行）被打开时，TeaBot 通过 `open_inject` 弹出高仿 WebView 覆盖层诱导输入网银登录凭据与信用卡号，或通过 `ask_syspass` / `change_pass` 弹出生物识别/锁屏密码更新弹窗窃取系统凭据。
  2. 木马每 10 秒向 `[C2-URL]/api/getkeyloggers` 与 `[C2-URL]/api/botupdate` 轮询与回传记录的击键和敏感输入内容，并同时拦截、隐藏和发送短信。
  3. 针对强双因素认证，TeaBot 支持 `grab_google_auth` 指令直接打开 Google Authenticator 应用并借助「检索窗口内容」读取动态验证码；同时借助 `start_client` 创建 `VirtualScreen` 循环持续截取实时屏幕画面回传至指定 IP 与端口，结合无障碍 `swipe_down` 等手势操作直接在受害者已信任真机上实施账户接管（ATO），彻底绕过银行“新设备注册（New Device Enrollment）”风控。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 远程指令 `change_pass` 触发一条 Toast 小弹窗提示，告知用户需要更新密码（锁屏图案）；`ask_syspass` 则触发系统生物识别授权弹窗以诱导验证。

---

### 真实样本静态逆向与代码对抗特征

* **`AndroidManifest.xml` 权限与服务声明特征**：
  Cleafy 提取的典型样本（包名 `trouble.canyon.van`，`minSdkVersion="24"`，`targetSdkVersion="30"`，`usesCleartextTraffic="true"`）声明了完整的高危权限组合，并注册了独立无障碍服务：
  ```xml
  <uses-permission android:name="android.permission.REQUEST_DELETE_PACKAGES"/>
  <uses-permission android:name="android.permission.GET_ACCOUNTS"/>
  <uses-permission android:name="android.permission.READ_PHONE_STATE"/>
  <uses-permission android:name="android.permission.INTERNET"/>
  <uses-permission android:name="android.permission.USE_BIOMETRIC"/>
  <uses-permission android:name="android.permission.KILL_BACKGROUND_PROCESSES"/>
  <uses-permission android:name="android.permission.MODIFY_AUDIO_SETTINGS"/>
  <uses-permission android:name="android.permission.SEND_SMS"/>
  <uses-permission android:name="android.permission.READ_SMS"/>
  <uses-permission android:name="android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS"/>
  <uses-permission android:name="android.permission.WRITE_SMS"/>
  <uses-permission android:name="android.permission.SYSTEM_ALERT_WINDOW"/>
  <uses-permission android:name="android.permission.RECEIVE_BOOT_COMPLETED"/>
  <uses-permission android:name="android.permission.RECEIVE_MMS"/>
  <uses-permission android:name="android.permission.WAKE_LOCK"/>
  <uses-permission android:name="android.permission.QUERY_ALL_PACKAGES"/>
  <uses-permission android:name="android.permission.FOREGROUND_SERVICE"/>
  <uses-permission android:name="android.permission.REQUEST_PASSWORD_COMPLEXITY"/>
  <uses-permission android:name="android.permission.RECEIVE_SMS"/>
  <uses-permission android:name="android.permission.USE_FULL_SCREEN_INTENT"/>

  <service android:name="cabbage.grace.solid.andaowidnAI0bdnaw"
           android:permission="android.permission.BIND_ACCESSIBILITY_SERVICE"
           android:enabled="true" android:exported="false">
      <intent-filter>
          <action android:name="android.accessibilityservice.AccessibilityService"/>
      </intent-filter>
      <meta-data android:name="android.accessibilityservice" android:resource="@xml/acsakpoaskopaj"/>
  </service>
  ```

![静态分析实景（报告原图）：TeaBot 样本 AndroidManifest.xml 声明的 20 项高危权限、VLC MediaPlayer 伪装标签及无障碍服务配置](../../../../assets/report_screenshots/p1_perm/www-cleafy-com-904f48a223_2e3e1420.png)

* **反分析与通信协议特征**：
  * **动态加载与垃圾代码**：采用 Dropper 架构动态加载第二阶段 `.dex` 载荷，并插入大量无意义垃圾代码（Junk Code）干扰逆向。
  * **三类 C2 接口**：
    * `[C2-URL]/api/botupdate`：每 10 秒发送一次 POST 请求汇报设备状态、短信管理器名称、捕获注入与窃取密码，使用固定单键 `"66"` 进行 XOR 加密，返回配置与远程指令。
    * `[C2-URL]/api/getkeyloggers`：每 10 秒执行 GET 请求获取需开启键盘记录的目标应用列表。
    * `[C2-URL]/api/getbotinjects`：感染初期发送未加密 JSON 包含全量已装应用包名，以拉取匹配银行注入脚本。
* **完整 C2 远程指令集**：
  `app_delete`、`ask_syspass`、`ask_perms`、`change_pass`、`get_accounts`、`kill_bot`、`mute_phone`、`open_activity`、`open_inject`、`reset_pass`、`start_client`（启动 `VirtualScreen` 实时截图回传）、`swipe_down`、`grab_google_auth`、`activate_screen`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [TeaBot, a new Android malware targeting banks in Europe - Cleafy Labs](https://www.cleafy.com/cleafy-labs/teabot)
