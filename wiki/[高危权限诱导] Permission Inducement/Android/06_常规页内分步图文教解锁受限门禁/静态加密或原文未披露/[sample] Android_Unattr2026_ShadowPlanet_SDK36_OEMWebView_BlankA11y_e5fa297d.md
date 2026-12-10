# [sample] Android 16 银行木马伪装 C6BANK 按机型投放 WebView 无障碍教程样本（e5fa297d：CN=editor 证书与空白无障碍服务）

* **攻击类型**：Android 银行覆盖层木马与无障碍抗撤权窃密（`EditorCert-Banker-2026` 家族 · 面向 Android 16 (`SDK 36`) 仅凭精简权限实现分机型 WebView 无障碍诱导 + 空白名无障碍服务配合 `isAccessibilityTool="true"` 隐身 + `MediaProjection` 录屏 + 屏幕调暗窃取锁屏 PIN + `performGlobalAction` 防撤权）
* **活跃时间与地区**：2026 年捕获 · 伪装为银行客户端 `C6BANK` 并含简体中文与英文组件串，与同年 `TikTok18+`（`a1416a25`）共享同一签发证书（本档案为单体在野 APK 静态与动态实测实样，未披露该单包独立感染量与涉案金额）
* **涉事软件与样本**：
  * 伪装应用与桌面名：`@string/my_app_name`（加密字符串，预筛显示为 `C6BANK`；另设多套可切换别名伪装为不可见 Unicode 字符、`SIM 卡工具`、`壁纸`、`Wi-Fi/下载` 及 `Play 商店`）
  * 包名与基础信息：`uplift.shadow.planet`（`targetSdkVersion` 36 / Android 16，体积 `5,540,721` 字节，含 4 个未商用加壳 DEX 文件共计 `6,140,892` 字节）
  * 恶意家族：`EditorCert-Banker-2026`
  * 签名证书主体：`Common Name: editor`（与 2026 年 `TikTok18+` 样本 `a1416a25` 同源签名证书）
  * 无障碍服务组件：`uplift.shadow.planet.dwvrhxxkiixpwpwd`（配置 `res/xml/suffhuqdmlcu.xml`：刻意不声明 `android:label` 与 `android:description`，却声明 `android:isAccessibilityTool="true"`、`typeAllMask`、`flagIncludeNotImportantViews`、`flagRetrieveInteractiveWindows`、`canRetrieveWindowContent="true"`、`canPerformGestures="true"`、`canTakeScreenshot="true"`、`canRequestFilterKeyEvents="true"`）
  * 权限与 DEX 高危原语：`AndroidManifest.xml` 实测含 18 项 `android.permission.*` 声明（按 `<uses-permission>` 口径计 15 项，含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`BIND_DREAM_SERVICE`、`FOREGROUND_SERVICE_MEDIA_PROJECTION`、`MANAGE_EXTERNAL_STORAGE`、`POST_NOTIFICATIONS`、`REQUEST_DELETE_PACKAGES`、`CAMERA`、`RECEIVE_BOOT_COMPLETED`、`WAKE_LOCK` 等）；DEX 命中 `a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`keyguard_pin_check`、`mediaprojection_capture`、`createVirtualDisplay`、`screen_brightness_zero`、`webview_js_interface`
  * 样本哈希与本地归档：`SHA-256: e5fa297d6ad6db8d44ecf767ce77ffc91147400c14f7c944699666f0157c653c`（本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/EditorCert-Banker-2026_e5fa297d6ad6db8d.apk`；原样本路径：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Unattributed__e5fa297d6a.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：透明主题冷启动、多别名隐身与加密门控校验

* **行为序列与强迫交互**：
  1. 样本以 `CN=editor` 证书签发，并在 `AndroidManifest.xml` 配置两个 `MAIN` 入口 `activity-alias`（`uplift.shadow.planet.A1` 使用 `@string/my_app_name` 伪装银行应用 `C6BANK`，`A2` 使用不可见字符 `@string/unicodchar` 配合 `notify` 图标隐匿桌面存在感），共同指向透明主题入口 `uplift.shadow.planet.Splasher`（`Theme.Translucent.NoTitleBar`、`exported="true"`）。
  2. 此外，Manifest 还预置了 `HomeSIM`、`HomeWallp`、`HomeSmsung`、`PlayS` 等多个 `enabled="false"` 的 `LAUNCHER` 活动（分别关联 `@string/simluncher`、`@string/wallpaperluncher`、`@string/downloadsluncher`、`@string/playluncher`），可在运行期动态切换为 SIM 卡工具、壁纸、Wi-Fi/下载或 Play 商店外观。
  3. 冷启动进入 `Splasher.onCreate()` 时，应用执行环境自检与加密串三重门控 `doebnajrfmg.twmbqnghwriznn.equals(k50.a(...)) && r0.t0() && r0.M0()`（同时内部方法 `c20` 拼装 `<指令前缀> <包名> <权限>` 命令串）；若门控未通过则静默退出而不暴露真实引导界面。
* **真实诱骗原话 / 界面文案**：本阶段全部应用名及门控字符串均经 `k50.a(byte[], byte[])` 异或加密存储，仅预筛桌面可见伪装名称 `"C6BANK"`，静态 DEX 中未见明文启动引导语。

![阶段 1 实景（本样本真机/模拟器实采 UTG 序列）：启动器检索后触发 `uplift.shadow.planet` 透明入口 `A1` 与后台组件 `bdavykqpfj` / `HomeSIM`，顶部通知栏出现应用通知 `<E>` 占位提示](../../../../assets/samples/android/e5fa297d6ad6_utg_storyboard.png)

#### 阶段 2：按手机品牌动态投放本地加密 `WebView` 无障碍教程

* **行为序列与强迫交互**：
  1. 门控校验通过后，`Splasher` 通过内部方法 `c` / `h` 装配本地加密 HTML 资产并由持有的 `WebView`（字段 `a`）加载渲染。
  2. 样本在 `assets/` 目录内置了 9 份针对不同 OEM 品牌与场景定制的离线加密 HTML 页面：包括按厂商分支的 `assets/acs_mi.html`（小米机型无障碍开启图文教程）、`assets/acs_sm.html`（三星机型无障碍开启图文教程）、`assets/acs_els.html`、`assets/acs_stct.html`，以及辅助外壳页 `assets/up_require.html`（更新提示）、`assets/uns.html`、`assets/s1s2s3s4.html`、`assets/launcher.html`、`assets/cht.html`。
  3. 页面内部按钮与 JS 桥回调通过 `k50.a(...)` 解密拼装跳转 Intent（DEX 中刻意不保留 `ACTION_ACCESSIBILITY_SETTINGS` 或 `com.android.settings` 明文字面量），引导用户前往系统“无障碍 → 已安装的服务”页面，不提供良性降级或跳过方案。
* **真实诱骗原话 / 界面文案**：本阶段 `assets/acs_*.html` 及 `assets/up_require.html` 在磁盘上均为 `k50.a` 异或加密密文（直接读取为乱码），静态阶段无法直接还原逐字诱骗文本。

#### 阶段 3：空白服务名与伪造 `isAccessibilityTool` 隐蔽授权

* **行为序列与强迫交互**：
  1. 用户被引导跳转至系统无障碍服务列表后，服务 `uplift.shadow.planet.dwvrhxxkiixpwpwd` 的配置文件 `res/xml/suffhuqdmlcu.xml` 刻意省略了 `android:label` 与 `android:description`，导致系统列表中该服务条目呈现为空白或仅露包名，使用户难以识别其身份与真实用途。
  2. 与此同时，配置文件显式声明 `android:isAccessibilityTool="true"`，企图借系统对无障碍工具的豁免机制隐藏“此服务可读取屏幕上的全部内容”的红色高危警告，从而大幅降低受害者警觉并促使其打开开关。
* **真实诱骗原话 / 界面文案**：系统无障碍列表条目因刻意留空 `android:label` 与 `android:description`，在设置界面不呈现正向用途说明文字。

#### 阶段 4：防撤权拦截、黑屏录屏掩护与锁屏 PIN/网银凭据窃取

* **行为序列与强迫交互**：
  1. 服务获权激活后，立即获得 `typeAllMask`、`flagIncludeNotImportantViews`、`flagRetrieveInteractiveWindows`、`canRetrieveWindowContent`、`canPerformGestures` 与 `canTakeScreenshot` 全套能力。
  2. 在 `dwvrhxxkiixpwpwd.*`（`V`、`m0`、`r0`、`x0`）与 `s.*`（`S0`、`V0`、`Y`、`Y0`、`Z`、`a0`）等十余个代码点中，木马直接调用 `AccessibilityService.performGlobalAction()`（执行 `GLOBAL_ACTION_BACK` / `HOME` 等全局返回或回主屏动作），一旦用户试图在系统设置中关闭无障碍或卸载应用，即通过全局动作与叠加层强制退出设置页完成防撤权对抗。
  3. 窃密阶段，木马联合调用 `screen_brightness_zero` 将屏幕亮度调至极暗或遮蔽屏幕、开启 `MediaProjection`（`createVirtualDisplay`）持续录屏，并结合 `KeyguardManager`（`keyguard_pin_check`）与 `WebView JSInterface` 在伪造锁屏或银行登录界面套取设备解锁 PIN 码与网银凭据。
* **真实诱骗原话 / 界面文案**：本阶段锁屏 PIN 与银行登录诱导文案均依赖运行时解密字符串或远端加载下发，静态未明文披露。

![阶段 4 实景（同序列真机参照）：无障碍获权后触发的挂锁安全引导与口令/PIN 强制输入流转对照（来自 Hawkshaw 样本实采 UTG：展示隐私授权后连续跳转挂锁图标引导页与数字/口令输入界面，用于对照说明本样本获权后结合 `KeyguardManager` 与 `screenBrightness=0` 弹出伪锁屏/安全校验页窃取解锁 PIN 码的交互形态）](../../../../assets/samples/android/4e0bcfc83f8a_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **全字符串与 HTML 资产异或加密（`k50.a`）**：
  * 样本包含 4 个明文未加壳 DEX（总计 `6,140,892` 字节），类结构与方法调用可读，但几乎所有界面提示串、`Settings` 跳转 Intent Action 与 `assets/` 下全部 9 份引导 HTML（`acs_mi.html`、`acs_sm.html`、`acs_els.html`、`acs_stct.html`、`up_require.html`、`uns.html`、`s1s2s3s4.html`、`launcher.html`、`cht.html`）均通过 `oxzskaywgusq.zysdoqxgnbz.cwymumgsewbbnkbbbhq.wxsrnqypzje.k50.a(byte[], byte[])` 按字节表异或加密，规避静态关键字扫描。
* **空白描述 + `isAccessibilityTool="true"` + 多伪装别名**：
  * `res/xml/suffhuqdmlcu.xml` 在不设置 `android:label`/`android:description` 的前提下声明 `android:isAccessibilityTool="true"`，同时开启 `flagRetrieveInteractiveWindows`、`canTakeScreenshot` 与 `canPerformGestures`；`activity-alias A2` 使用 `@string/unicodchar` 不可见字符隐藏桌面入口，并预置 4 个禁用状态的系统工具/商店伪装 `LAUNCHER` 入口随时切换。
* **核心代码与资源锚点**：
  * `uplift.shadow.planet.Splasher#onCreate` / `#c` / `#h`：透明启动入口、三重条件门控及按 OEM 加载 `WebView` 引导 HTML。
  * `oxzskaywgusq.zysdoqxgnbz.cwymumgsewbbnkbbbhq.wxsrnqypzje.k50#a`：全量字符串与加密 HTML 解码器。
  * `res/xml/suffhuqdmlcu.xml`：无障碍服务 `uplift.shadow.planet.dwvrhxxkiixpwpwd` 的空白名称与全权能力声明。
  * `uplift.shadow.planet.dwvrhxxkiixpwpwd.*` & `uplift.shadow.planet.s.*`：十余处 `AccessibilityService.performGlobalAction` 防撤权与全局操控调用点。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本档案为单体在野 Android APK 样本的静态逆向与运行期取证记录（无新增独立外网网页报道）；关联主事件档案：[[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[密码框诱导] Credential Phishing/[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马.md)
* **真实下载样本**：
  * `SHA-256: e5fa297d6ad6db8d44ecf767ce77ffc91147400c14f7c944699666f0157c653c`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/EditorCert-Banker-2026_e5fa297d6ad6db8d.apk`
  * 原始样本与静态审计目录：[Unattributed__e5fa297d6a.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Unattributed__e5fa297d6a.apk) ｜ [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Unattributed__e5fa297d6a/静态审计报告.md)
