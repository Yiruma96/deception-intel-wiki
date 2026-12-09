# [sample] Android EventBot 伪装 Flash Update 15 秒延迟悬浮窗与 RC4 伪字体载荷窃密实样

* **攻击类型**：移动银行木马（Mobile Banking Trojan）· 伪造 Adobe Flash 更新程序诱导侧载、15 秒延迟 `TYPE_SYSTEM_ALERT` 不可取消悬浮图文教学、RC4 加密伪字体载荷隐藏、无障碍自动点击电池豁免及银行/OTP 凭据窃取
* **活跃时间与地区**：`2020` 年捕获归档（MalRadar 2014–2021 样本池，对应 Cybereason 2020 年披露的 EventBot 银行木马家族） · 主要针对欧洲及全球手机银行与金融应用用户 · 原有档案未披露本单包具体感染量或涉案金额
* **涉事软件与样本**：伪装应用名 `Flash Update`（宣称 Adobe Flash Player 更新/修复程序；包名 `com.example.eventbot`，`2020` 年，`targetSdk=21`，体积 `2,002,557` 字节）；恶意家族 `EventBot`；无障碍服务类 `com.example.eventbot.events`（列表名与描述均使用 `Flash Update`）；二阶段加密载荷 `assets/fonts/default.ttf`（RC4 加密 JAR，密钥 `cfg.gatePublicKey='7e89013da4660c162aae1a624080eb48b330e7148f32b0105869977614affd63'`，解密为 `libgoogle.jar` / `com.lib`）；C2 端点 `ora.studiolegalebasili.com`、`ora.carlaarrabitoarchitetto.com`；Manifest 实测声明 16 项权限（旧档案摘要记为 12 项），含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`；SHA-256 `07897d02689c2b0afac32315d3dbf28226094e94fa525b23fb555fbf6ca93e0f`；本地路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/EventBot_07897d02689c2b0a.apk`、`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/EventBot__07897d0268.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充 Flash Update 侧载与高敏权限索取及入口隐身

* **行为序列与强迫交互**：
  1. 攻击者将 `EventBot` 木马包装为常见的 `Adobe Flash Player` 更新组件 `Flash Update` 诱导用户侧载安装。
  2. 在系统旧版兼容权限选择页面中，应用向用户申请访问设备照片/媒体文件（`Files and media`）以及收发与查看短信（`SMS`）等高敏权限。
  3. 用户点击桌面 `Flash Update` 图标冷启动后，`com.example.eventbot.MainActivity.onCreate` 仅在后台启动 `com.example.eventbot.service` 并立即调用 `finish()` 退出自身界面，不在前台留下可疑窗口痕迹。
* **真实诱骗原话 / 界面文案**：

> **【实测权限选择页原文（提取自本样本实拍画面）】**
> * `"Choose what to allow Flash Update to access"`（选择允许 Flash Update 访问的内容）
> * `"Files and media: access photos, media, and files on your device"` / `"SMS: send and view SMS messages"`（文件与媒体：访问您设备上的照片、媒体和文件 / 短信：发送和查看短信）

![阶段 1 实景（本样本实测画面）：系统权限页标题“Choose what to allow Flash Update to access”，预置开启 Files and media 与 SMS 两项权限开关，底部为 Cancel 与 Continue 按钮](../../../../assets/samples/android/07897d02689c_emu_step1.png)

#### 阶段 2：后台 RC4 解密载荷、15 秒延迟与不可取消悬浮图文教学

* **行为序列与强迫交互**：
  1. 后台服务 `com.example.eventbot.service.onCreate` 调用 `loadLib(this, 1, true)` 与 `fallbackLib`，读取伪装成字体文件的 `assets/fonts/default.ttf`，使用硬编码密钥 `cfg.gatePublicKey` 进行 RC4 解密还原出二阶段模块 `libgoogle.jar`（内含 `102 KB` `classes.dex` 及核心类 `com.lib`），并通过 `DexClassLoader` 反射实例化运行。
  2. `com.lib$2.run` 启动权限索取线程并故意休眠 `permissionsDelay = 15` 秒以规避短时动态分析沙箱；随后进入 `while(true)` 检测循环，一旦发现自身无障碍服务尚未开启，立即拉起 `com.example.eventbot.activity(mode=2)` -> `com.lib.requestA11yAlert`。
  3. 木马构建一个设置了 `setCancelable(false)` 且提升至系统级悬浮层（`Window.setType(2003)`，`TYPE_SYSTEM_ALERT`）的无标题 `AlertDialog`，内部嵌 `WebView` 加载 `@string/hint_text` 与两张真实系统设置截图（`assets/1.jpg`、`assets/2.jpg`），以故障恐吓和两步图文手把手教唆用户前往系统设置开启无障碍。
  4. 弹窗底部仅提供唯一正向按钮 `"Enable Flash Update"`，无取消、跳过或稍后再说出口，点击后由 `com.lib$3.onClick` 携带 flags `1409286144`（`0x54000000`）直接跳转系统 `android.settings.ACCESSIBILITY_SETTINGS`。
* **真实诱骗原话 / 界面文案**：

> **【15 秒延迟系统悬浮 WebView 图文教学弹窗原文（`res/values/strings.xml`）】**
> * 正文与分步指示（`hint_text`）：`"Flash Update will not work correctly. 1. Select Flash Update in Settings 2. Turn on it"`（Flash Update 将无法正常工作。1. 在设置中选择 Flash Update。2. 打开它。）
> * 唯一按钮（`hint_button`）：`"Enable Flash Update"`（启用 Flash Update）
> * 备用加载横幅素材（`banner_text`）：`"System updating, please wait..."`（系统正在更新，请稍候……）
>
> **【系统无障碍服务列表项说明原文（`accessibility_config_text`）】**
> * `"You must enable Flash Update in order to get full functionality of the application. Flash Update will not work correctly."`（您必须启用 Flash Update 才能获得本应用的完整功能。Flash Update 将无法正常工作。）

#### 阶段 3：每 15 秒拒权死循环重弹与获权后自动点击电池豁免

* **行为序列与强迫交互**：
  1. 若用户未打开无障碍开关便从系统设置返回，或尝试按返回键退出，后台 `while(true)` 循环每 15 秒复查 `isA11y(context, "events")` 仍为 `false`，随即再次拉起同一不可取消的 2003 悬浮 `AlertDialog`，直至用户授权为止。
  2. 一旦无障碍绑定成功，`com.example.eventbot.events.onServiceConnected` 立即调用 `setServiceInfo` 与 `com.lib.doAutorun`，并通过 `requestOptimizationsIgnored` 跳转“忽略电池优化”系统设置页，同时向无障碍注入模块下发 JSON 自动点击指令，匹配含应用名 `background` 字样的对话框自动点击 `button1`（“允许”），无需用户手动确认。
  3. 完成保活授权后，`com.lib.minimizeAll()` 发送 `HOME` Intent（flags `268468224`）将自身界面压回桌面隐藏活动痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增长句，拒权循环复用阶段 2 悬浮教程弹窗。

#### 阶段 4：金融覆盖层窃密与高优短信/OTP 拦截

* **行为序列与强迫交互**：
  1. 立足无障碍服务、悬浮窗及 `READ_SMS`/`RECEIVE_SMS`/`WAP PUSH` 高优短信监听能力，木马从远端 C2 端点（`ora.studiolegalebasili.com`、`ora.carlaarrabitoarchitetto.com`）接收指令或下载 `WORKING_LIB=libgoogle.jar` 更新包。
  2. 当需要截获网银凭据或展示固定拦截页（`isNeedPinned` 触发 `showPinnned`）时，在目标应用之上弹出高仿银行登录与卡密表单（DEX 静态字符串命中 `password`、`login`、`signin`、`sign-in`、`bank`、`webview`），配合短信与按键记录收割网银账号密码及一次性验证码。
* **真实诱骗原话 / 界面文案**：远端 C2 下发覆盖层具体文案未落盘于本地 APK；同序列二阶段银行卡核验覆盖层交互形态参见下方参照图。

![阶段 4 实景（同行为序列通用绑卡覆盖层参照，非本样本品牌 UI）：移动网银覆盖层二阶段银行卡信息填写表单（Enter card details / Card number / Continue）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **壳层与伪字体 RC4 二阶段载荷机制**：
  * 壳层主 DEX 未加壳（单 DEX 共 `2,752,464` 字节），仅承载启动器、Service 与 RC4 解密器；全部无障碍引导、自动点击注入与远控核心逻辑隐藏于 `assets/fonts/default.ttf`（实为 RC4 加密 JAR）。
  * 解密密钥在代码中命名为公钥伪装字段 `cfg.gatePublicKey`（`'7e89013da4660c162aae1a624080eb48b330e7148f32b0105869977614affd63'`），经同算法解密后得到 `102 KB` 的 `com.lib` 二阶段 DEX。
* **获权后自动点击电池优化白名单 JSON 注入载荷**：
  ```json
  {
    "com.android.settings": {
      "inject": [
        {
          "id": ".*:id/button1",
          "action": "CLICK",
          "options": {"type": "TYPE_WINDOW_STATE_CHANGED"},
          "exist": {"byText": "(?sim)(.*background.*Flash Update.*|.*Flash Update.*background.*)"},
          "isNext": true
        }
      ],
      "once": true
    }
  }
  ```
* **关键权限与字符串锚点**：
  * Manifest 实测包含 16 项 `android.permission.*` 权限，涵盖 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`；DEX 内命中 `password`、`login`、`signin`、`sign-in`、`bank`、`webview` 登录覆盖特征串（原静态目录未完成动态跑通，且 `CERT.RSA` 证书来源在本地自动化字段中未展开核验）。
  * 核心代码锚点：`com.example.eventbot.MainActivity.onCreate`、`com.example.eventbot.service.loadLib`/`fallbackLib`、`com.lib.requestA11yAlert`、`com.lib$3.onClick`、`com.lib.requestPermissions`、`com.example.eventbot.events.onServiceConnected`、`com.lib.requestOptimizationsIgnored`、`com.lib.minimizeAll`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cybereason: EventBot: A New Mobile Banking Trojan is Born](https://www.cybereason.com/blog/eventbot-a-new-mobile-banking-trojan-is-born)
* **真实下载样本**：
  * MalwareBazaar 归档：[07897d02689c2b0afac32315d3dbf28226094e94fa525b23fb555fbf6ca93e0f](https://bazaar.abuse.ch/sample/07897d02689c2b0afac32315d3dbf28226094e94fa525b23fb555fbf6ca93e0f/)
  * 完整 SHA-256：`07897d02689c2b0afac32315d3dbf28226094e94fa525b23fb555fbf6ca93e0f`
  * 本地路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/EventBot_07897d02689c2b0a.apk`、`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/EventBot__07897d0268.apk`（静态审计报告：`无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/EventBot__07897d0268/静态审计报告.md`）
