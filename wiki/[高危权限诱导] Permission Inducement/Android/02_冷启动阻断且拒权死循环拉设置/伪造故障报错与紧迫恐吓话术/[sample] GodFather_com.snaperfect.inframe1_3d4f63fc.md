# [sample] GodFather 音乐播放器伪装木马（`MYT Müzik` / `com.snaperfect.inframe1` / `3d4f63fc`）无障碍循环拉起与覆盖层窃密样本剖析

* **攻击类型**：密码框诱导 · 冒充音乐播放器诱导开启无障碍全权控制、拒权循环重拉设置并实施网银覆盖层与录屏劫持的 Android 银行木马
* **活跃时间与地区**：2024-02-29 14:36:26（MalwareBazaar 首次捕获） · 土耳其语区及多语言受众（应用名 `MYT Müzik`，内置英文/中文多语种诱骗与金融关键词） · 样本文件 `base.apk` 体积 `4,628,592` 字节，含 1 个未加壳 DEX（`4,533,856` 字节），声明 `24` 项权限
* **涉事软件与样本**：
  * **恶意家族**：`GodFather`
  * **伪装应用与包名**：应用名 `MYT Müzik`，包名 `com.snaperfect.inframe1`，`minSdk=26` / `targetSdk=31`，标签 `apk, GodFather, signed`，SHA-256 `3d4f63fc88ec8a4dfc9a5c3fee1a59ded40bbb2f4f04ed937c135b144e8a166d`
  * **核心伪装组件**：入口与高混淆 Activity（含 `com.snaperfect.inframe1.monogenesymethanating`、`com.snaperfect.inframe1.Activitys.calamaroidblennometritis` 等）；伪装通讯软件 Viber 命名空间的远控与无障碍组件 `com.viber.voip.MediaProjectionRequestActivity`、`com.viber.voip.InputService`、`com.viber.voip.MainService`
  * **高危权限与能力**：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`CALL_PHONE`、`FOREGROUND_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`；DEX 命中 `AccessibilityNodeInfo`、`AccessibilityService`、`MediaProjection`、`createVirtualDisplay`
  * **外联 URL 记录**：`https://plus.google.com/`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/GodFather_3d4f63fc88ec_3d4f63fc88ec8a4dfc9a5c3fee1a59ded40bbb2f4f04ed937c135b144e8a166d.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GodFather_3d4f63fc88ec8a4d.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：音乐播放器马甲投递与无界面冷启动

* **行为序列与强迫交互**：
  1. 攻击者将木马伪装为土耳其热门音乐下载工具 `MYT Müzik` 投递给受害者，包名使用 `com.snaperfect.inframe1`。
  2. 受害者安装后点击桌面图标冷启动，进入高混淆启动页 `com.snaperfect.inframe1.Activitys.calamaroidblennometritis`；画面除白底中央一枚暗红色圆底白色 `M` 字折线图标外无任何可见功能文案或播放器界面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内引导文本。

![阶段 1 实景（本机实拍）：SHA-256 3d4f63fc88ec 真机冷启动画面，进入 calamaroidblennometritis 空白活动页，白底屏幕居中显示暗红色圆底白色 M 形图标](../../../../assets/samples/android/3d4f63fc88ec_raw_frame.png)

#### 阶段 2：假更新通知诱导与拒权循环重拉无障碍设置

* **行为序列与强迫交互**：
  1. 启动后应用自动跳转至 Android 系统无障碍设置列表（`Accessibility`），在 `DOWNLOADED APPS` 栏展示 `MYT Müzik`（默认 `Off`），同时持续向通知栏投放“请激活以使更新生效”的悬浮通知横幅诱导点击。
  2. 用户点入 `MYT Müzik` 服务详情并尝试开启开关时，系统弹出全权控制警告框（`Allow MYT Müzik to have full control of your device?`）。
  3. 真机 UTG 测试确认该样本具有强迫拒权回环机制：当用户点击 `Deny`（拒绝）后，约 `2s` 退回红底图标启动页，通知横幅再次弹出，并在 `5.5s` 内重新强制拉起系统无障碍列表（`RELAUNCHED_A11Y_SETTINGS`），持续施压直至受害者授权。
* **真实诱骗原话 / 界面文案**：

> **【样本通知横幅诱导文案（真机实测截图内文本）】**
> * `"MYT Müzik: Please activate for updates to be active"`（MYT Müzik：请激活以使更新生效）

![阶段 2 实景（本机实拍）：SHA-256 3d4f63fc88ec 完整 8 帧真机 UTG 状态流转图，展示冷启动跳转无障碍列表、顶部弹窗通知「MYT Müzik: Please activate for updates to be active」、服务详情与全权控制警告框，以及点击 Deny 后 5.5 秒再次重拉无障碍设置界面的强迫循环](../../../../assets/samples/android/3d4f63fc88ec_utg_storyboard.png)

#### 阶段 3：冒充通讯组件监测银行应用并渲染凭据覆盖层

* **行为序列与强迫交互**：
  1. 一旦受害者授权无障碍服务，伪装在 Viber 命名空间下的 `com.viber.voip.InputService` 与 `MainService` 即开始运行，利用 `QUERY_ALL_PACKAGES` 探测目标银行/钱包客户端。
  2. 当受害者打开金融应用时，木马结合 `SYSTEM_ALERT_WINDOW` 或无障碍覆盖层压栈全屏仿冒登录与银行卡重验界面，收集密码、PIN、CVV、OTP 验证码及助记词（`seed`）等敏感信息。
* **真实诱骗原话 / 界面文案**：原文未披露特定目标银行覆盖层的完整上下文原话；静态字符串扫描命中 `accessibility`、`服务`、`update`、`更新`、`password`、`密码`、`pin`、`cvv`、`otp`、`seed`、`install`、`overlay`、`chrome`、`security`、`verify`、`bank`、`loan`、`credit` 等诱骗与金融关键词。

![阶段 3 实景（同序列机制参照）：移动网银木马侦测目标应用切前台后压栈的通用 WebView 登录表单参照画面，页面展示「Hey, Login Now」标题、账号输入框与「Next」按钮](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 3 实景（同序列机制参照）：套取登录凭据后串联的二阶段银行卡号与 CVV 核验 WebView 覆盖层参照画面，显示「Enter card details」、卡组织标识、「Card number」输入框及蓝色「Continue」按钮](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

#### 阶段 4：拉起 `MediaProjection` 录屏与通信录/电话协同窃密

* **行为序列与强迫交互**：
  1. 样本通过 `com.viber.voip.MediaProjectionRequestActivity` 请求屏幕共享授权，调用 `MediaProjection` 与 `createVirtualDisplay` 实时回传屏幕画面。
  2. 同时利用 `READ_CONTACTS` 与 `CALL_PHONE` 权限读取联系人及干预通话，配合无障碍服务和省电白名单（`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）保持后台持久化运行并完成资金盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **包结构与壳层状态**：样本为未加壳标准 APK（`4,628,592` 字节），包含 1 个明文可读 DEX（`4,533,856` 字节），未使用 Flutter (`libapp.so=False`)、UniApp 或内置静态 WebView 资产（覆盖层页面依赖动态加载）。
* **高混淆组件与跨家族伪装拓扑**：
  * **随机词根混淆类**：主体 Activities 与 Services 大量采用无意义英文生造词缀命名以混淆人工分析，例如：
    * Activities：`com.snaperfect.inframe1.monogenesymethanating`、`com.snaperfect.inframe1.Activitys.pasteurellasstomatocace`、`com.snaperfect.inframe1.Activitys.anticulariamossinwoven`、`com.snaperfect.inframe1.Activitys.causerperiosteal`、`com.snaperfect.inframe1.Activitys.SeanPolystictus`、`com.snaperfect.inframe1.Activitys.iceboundundevelopmentally`、`com.snaperfect.inframe1.Activitys.gnomidefibrolitic`、`com.snaperfect.inframe1.Activitys.calamaroidblennometritis`、`com.snaperfect.inframe1.Activitys.estriatealkaligen`、`com.snaperfect.inframe1.Activitys.nonserialityqindar`
    * Services：`com.snaperfect.inframe1.Services.faithkeepingmistfall`、`com.snaperfect.inframe1.Services.indisposingcinnamonwood`、`com.snaperfect.inframe1.Services.granulocytopoiesisunmetamorphic`、`com.snaperfect.inframe1.linenshyperlogicality`
  * **Viber 命名空间劫持组件**：核心恶意载荷统一藏身于 `com.viber.voip.*` 下，包括 `com.viber.voip.MediaProjectionRequestActivity`、`com.viber.voip.InputService` 与 `com.viber.voip.MainService`。
* **权限与字符串特征**：`AndroidManifest.xml` 声明 `24` 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`CALL_PHONE`、`FOREGROUND_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`（无独立 XML 配置文件声明）；DEX 明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`MediaProjection`、`createVirtualDisplay`，外联域名记录 `https://plus.google.com/`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（3d4f63fc）](https://bazaar.abuse.ch/sample/3d4f63fc88ec8a4dfc9a5c3fee1a59ded40bbb2f4f04ed937c135b144e8a166d/)
  * [样本外联域名记录（plus.google.com）](https://plus.google.com)
* **真实下载样本**：
  * **MalwareBazaar**：[https://bazaar.abuse.ch/sample/3d4f63fc88ec8a4dfc9a5c3fee1a59ded40bbb2f4f04ed937c135b144e8a166d/](https://bazaar.abuse.ch/sample/3d4f63fc88ec8a4dfc9a5c3fee1a59ded40bbb2f4f04ed937c135b144e8a166d/)
  * **SHA-256**：`3d4f63fc88ec8a4dfc9a5c3fee1a59ded40bbb2f4f04ed937c135b144e8a166d`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/GodFather_3d4f63fc88ec_3d4f63fc88ec8a4dfc9a5c3fee1a59ded40bbb2f4f04ed937c135b144e8a166d.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GodFather_3d4f63fc88ec8a4d.apk`
