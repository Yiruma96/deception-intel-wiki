# [sample] Android 14 俄语卡片向导木马「VideoZapisDTP」（`1773556f`）无障碍、短信、VPN 与通知四权并索及反卸载踢屏样本剖析

* **攻击类型**：高危权限诱导 · Android 14（`targetSdk=34`）冷启动不可返回卡片向导、无障碍/默认短信/VPN/通知使用权四权并索、双 `activity-alias` 图标隐藏与获权后反卸载踢回桌面
* **活跃时间与地区**：2026 年在野捕获（归档于 `MalwareBazaar_2022_2026` 样本池） · 面向俄语用户分发（同时内置英文默认卡片/提示界面与俄语系统无障碍描述及按钮文案） · 实样未加壳，APK 体积 `1,191,271` 字节（含 1 个明文 DEX，体积 `1,592,340` 字节），具体感染规模与涉案金额未在单包样本档案中披露
* **涉事软件与样本**：
  * **伪装应用与包名**：`VideoZapisDTP`（俄语意为「行车记录/交通事故视频」） / `com.devstudio.reader`（`targetSdk=34`，宣称为视频录制工具，获权后主界面伪装为 `https://rutube.ru` 视频站）
  * **无障碍服务类与列表显示**：`com.base.template.services.GuardAccessibilityService`（未配置 `android:label`，系统无障碍列表回退仅显示应用名 `VideoZapisDTP`；`settingsActivity` 指向不存在的 `com.app.shadow.OnboardingActivity`）
  * **签名证书**：未解析出 V1 签名证书主体
  * **恶意家族**：`VideoZapisDTP-2026`（`Unattributed` 同源模板）
  * **外联掩护域名**：`https://www.google.com`（引导页背景 WebView 默认地址 `OnboardingConfig.WEBVIEW_URL`）、`https://rutube.ru`（获权后主界面伪装视频站）
  * **声明高危权限（Manifest 实测 35 项权限，旧摘要记 30 项）**：`BIND_ACCESSIBILITY_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`CAMERA`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、通知使用权（`ACTION_NOTIFICATION_LISTENER_SETTINGS`）及 `StealthVpnService`
  * **SHA-256**：`1773556f99489337e6152d3736ab4f0b8df56c47501b8ef10145a4cb7d3baa94`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/VideoZapisDTP-2026_1773556f99489337.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动不可返回分流与全屏点击拦截层初始化

* **行为序列与强迫交互**：
  1. 受害者点击桌面图标冷启动 `com.base.template.MainActivity` 后，`onCreate` 检查 `SharedPreferences("setup").getBoolean("done", false)`；在未完成授权前，应用立即拉起 `com.base.template.OnboardingActivity` 并调用 `finish()` 销毁自身，无任何正常业务界面可回退。
  2. `OnboardingActivity` 对所有 `AppTask` 调用 `setExcludeFromRecents(true)` 以从系统最近任务列表中隐身，同时 `onBackPressed()` 被重写为空实现，彻底屏蔽物理返回键与手势返回。
  3. 引导页采用双形态探测设计：`onCreate` 先尝试打开 `assets/onboarding_stealer.html`（本地 HTML 引导模式）；本样本包内未打包该 HTML 文件，探测抛出异常后自动回退至原生卡片向导分支——在黑色根布局（`-16777216`）上叠加加载 `OnboardingConfig.WEBVIEW_URL`（默认 `https://www.google.com`，后续转入 `https://rutube.ru`）的全屏 `WebView`、全屏可点击/可聚焦拦截层 `blocker View`（阻断底层页面交互）以及底部圆角卡片容器 `cardContainer`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段独立文案（纯冷启动路由与黑底全屏拦截布局初始化）。

#### 阶段 2：原生卡片向导串行强索通知、默认短信、电池优化与 VPN 四项高危权限

* **行为序列与强迫交互**：
  1. 原生 `StealerCard` 卡片按序列逐项推进，未在界面提供任何「跳过」或「暂不」出口，且顶部常驻 `"VideoZapisDTP - Finish setup"` 通知催促完成配置。
  2. **通知使用权（`case 5`）**：`OnboardingActivity$buildCards$2#invoke` 检查 `hasNotifAccess()` 为假后，弹出包含自绘铃铛图标与渐变按钮的圆角卡片，点击即跳转系统 `ACTION_NOTIFICATION_LISTENER_SETTINGS`。
  3. **默认短信应用与通信权限（`case 2 / 4`）**：若 `isDefaultSms()` 为假，应用先以原生 `"SMS Access"` 卡片请求继续，随即触发系统 `"Set VideoZapisDTP as your default SMS app?"` 默认短信选择器（`ACTION_CHANGE_DEFAULT`）及运行时权限弹窗（`requestPermissions` 请求 `SEND_SMS`、`READ_SMS`、`READ_CONTACTS`、`CALL_PHONE` 等）。
  4. **电池优化白名单、自启动与 VPN（`case 2 / 3 / 4`）**：继续串行跳转 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 忽略电池优化、厂商自启动管理页（`OemAutoStart.resolve`）以及 `VpnService.prepare` 系统 VPN 授权对话框。
* **真实诱骗原话 / 界面文案**：

> **【真机模拟器实采原生卡片、催办通知与默认短信弹窗文案（`1773556f9948` 实拍）】**
> * 顶部催办通知：`"Finish setup"` / `"VideoZapisDTP needs to complete setup to work prop.."`（“完成设置 / VideoZapisDTP 需要完成设置才能正常……”）
> * 底部原生授权卡片：`"SMS Access"` / `"Required to access this resource"` / `"Continue"`（“短信访问 / 访问此资源需要此权限 / 继续”）
> * 系统默认短信选择器：`"Set VideoZapisDTP as your default SMS app?"`（“将 VideoZapisDTP 设为您的默认短信应用吗？”——选项：`Messages (Current default)`、`VideoZapisDTP`，按钮：`Cancel` / `Set as default`）
>
> **【DEX 硬编码 XOR 解密卡片按钮文案（`OnboardingActivity.showNextCard`）】**
> * `"Для доступа к данному ресурсу"`（“要访问此资源”）

![阶段 2 实景（本机实拍）：VideoZapisDTP（`1773556f9948`）模拟器运行实采，背景为 `rutube.ru` 断网提示页，前景弹出「Set VideoZapisDTP as your default SMS app?」系统默认短信选择器，底部为「SMS Access / Required to access this resource / Continue」原生卡片](../../../../assets/samples/android/1773556f9948_emu_step1.png)

![阶段 2 实景（本机实拍）：同一向导界面顶部叠加常驻通知横幅「Finish setup — VideoZapisDTP needs to complete setup to work prop..」，持续催促完成授权流程](../../../../assets/samples/android/1773556f9948_emu_step2.png)

#### 阶段 3：ROM 专参直跳无障碍详情页与 `onResume` 拒权死循环重弹

* **行为序列与强迫交互**：
  1. 在无障碍卡片阶段（`buildCards$2#invoke case 8`），程序调用 `Headers$Companion.isEnabled()` 检测无障碍服务状态；未启用时直接构造携带 `android.intent.extra.COMPONENT_NAME`（值为 `com.base.template.services.GuardAccessibilityService` 的 `flattenToString()`）的 `android.settings.ACCESSIBILITY_DETAILS_SETTINGS` Intent 直跳本应用详情页。
  2. 在 Android 14（`targetSdk=34`）受限或跳转异常时，代码捕获异常并回退至 `android.settings.ACCESSIBILITY_SETTINGS`（flags `0x14000000`），同时附加 `:settings:fragment_args_key` 与 `:settings:show_fragment_args` 等多套 OEM ROM 专用参数定位条目。
  3. 系统无障碍列表与详情页中，恶意服务刻意不配置 `android:label`（仅显示桌面应用名 `VideoZapisDTP` 掩盖 `GuardAccessibilityService` 真实身份），并用俄语描述谎称仅用于「保障应用稳定运行」。
  4. **拒权死循环机制**：若用户未开启开关即返回，`OnboardingActivity#onResume` 校验 `checkGranted.invoke()` 为假后直接阻塞不推进；`skipGranted()` 仅跳过已授权卡片而保留未授权卡片，`OnboardingActivity$$ExternalSyntheticLambda12` 定时器（`4500ms`）与自启动分支（`400ms`）反复触发重绘同一张卡片，叠加返回键屏蔽，迫使受害者必须前往设置开启权限。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表/详情页服务描述（`res/values/strings.xml` `r_wwvyyvwokopz` -> `res/xml/r_pvbqgtrefwgj.xml`）】**
> * `"Служба специальных возможностей для стабильной работы приложения."`（“用于保障应用稳定运行的特殊能力服务。”）

#### 阶段 4：伪装 `rutube.ru` 视频站掩护与 `GuardAccessibilityService` 三连拍踢出设置反卸载

* **行为序列与强迫交互**：
  1. 当所有卡片授权校验通过后，`OnboardingActivity#finalizeSetup()` 将 `SharedPreferences("setup")` 的 `"done"` 置为 `true`，将 `blocker` 与 `cardContainer` 透明度渐变隐藏（`alpha -> 0`），并启动主进程 `CommandService`、独立守护进程 `GuardianService(:g)`、`StealthVpnService` 及 `CallForwardHelper.schedule()` 呼叫转移调度，同时在 `MainActivity` 中通过 WebView 加载 `https://rutube.ru` 充当正常视频站掩护，并可配合 `HiddenAlias` / `VisibleAlias` 双别名开关隐藏桌面图标。
  2. 一旦 `GuardAccessibilityService` 激活，其 `onAccessibilityEvent` 持续监听 `TYPE_WINDOW_STATE_CHANGED` 与 `TYPE_WINDOW_CONTENT_CHANGED`。每当检测到前台窗口包名命中 `com.android.settings`、40 余种国产及原生厂商设置/安全中心/权限管理包名、`packageinstaller`、`uninstall` / `uninstaller`、`permissioncontroller` 或 `com.android.vending` 应用详情页（节点同时出现本应用名与 `uninstall` 字样）时，立即触发 `blockAndGoHome()`。
  3. `blockAndGoHome()` 首先执行 `performGlobalAction(GLOBAL_ACTION_HOME)`，随后在 `50ms`、`100ms`、`180ms` 延迟窗口内再连续补发三次返回桌面动作（带 `400ms` 节流），将试图撤权或卸载的受害者强行踢出设置与安装器界面，同时借助已获取的短信与通话权限实施长期窃密与呼叫转移。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面话术（后台静默拦截撤权与卸载操作，前台仅以 `https://rutube.ru` 页面掩护）。

---

### 真实样本静态逆向与代码对抗特征

* **容器与载荷结构**：
  * 未加壳标准单 DEX APK（1 个明文 `classes.dex`，大小 `1,592,340` 字节，无商用加壳特征），`AndroidManifest.xml` 实测声明 35 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`CAMERA`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）。
* **字符串 XOR 加密与多别名身份混淆**：
  * 全部核心引导文案、跳转 Action 及 Intent Extra 均以 XOR 加密字节数组硬编码于 DEX 中，运行期经混淆解密方法 `۟ۤۡۡ.decode()` 动态还原；未打包 `assets/onboarding_stealer.html`，运行期探测缺失后走原生 `StealerCard` 卡片机分支。
  * Manifest 声明 `HiddenAlias`（默认启用）与 `VisibleAlias`（默认禁用）两个 `LAUNCHER` 入口 `activity-alias`，配合 `HIDE_ICON` 开关控制图标显隐；无障碍配置 `res/xml/r_pvbqgtrefwgj.xml` 开启 `canRetrieveWindowContent="true"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`，未限定 `packageNames` 全局通配监听，并将 `settingsActivity` 指向虚构组件 `com.app.shadow.OnboardingActivity`。
* **核心代码锚点**：
  * 冷启动与不可取消卡片向导：`com.base.template.MainActivity#onCreate`、`com.base.template.OnboardingActivity#onCreate` / `#onResume` / `#skipGranted` / `#showNextCard` / `#onBackPressed`、`OnboardingActivity$buildCards$2#invoke`、`OnboardingActivity#finalizeSetup`。
  * 获权后反卸载踢屏：`com.base.template.services.GuardAccessibilityService#onAccessibilityEvent`、`#blockAndGoHome`（`50/100/180ms` 连续 `GLOBAL_ACTION_HOME`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本篇基于 `MalwareBazaar_2022_2026` 样本池在野实样静态逆向与模拟器实测编写；关联主事件档案见同目录 `[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案.md`）
* **真实下载样本**：
  * 样本来源：`MalwareBazaar`（`MalwareBazaar_2022_2026` 样本池）
  * 样本 SHA-256：`1773556f99489337e6152d3736ab4f0b8df56c47501b8ef10145a4cb7d3baa94`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/VideoZapisDTP-2026_1773556f99489337.apk`
  * 实测样本与静态审计归档：[Unattributed__1773556f99.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Unattributed__1773556f99.apk) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Unattributed__1773556f99/静态审计报告.md)
