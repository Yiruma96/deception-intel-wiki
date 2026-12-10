# [sample] Octo（com.standhave03 / 144cb58b）原生壳解密高熵载荷、零文本密度引导页与双层拒权死循环逆向剖析

* **攻击类型**：高危权限诱导 · 仿冒 Google Play 诱导授予电池优化白名单与 Android 无障碍服务（Accessibility Service），叠加零文本密度视觉引导与双重拒权循环
* **活跃时间与地区**：2023 年在野捕获（MalwareBazaar 实测样本编号 `MB_107`）· 面向英语受众（全英文弹窗、通知与服务说明）· 真机模拟器（`emulator-5556`）实测复现共 10 帧完整轨迹（0 截断），拒权探测结论为 `RELAUNCHED_LURE_DIALOG`
* **涉事软件与样本**：伪装应用名 `Google Play`（应用与无障碍服务均复用 `@string/a="Google Play"`） ｜ 恶意家族 `Octo`（Coper / ExobotCompact 演进系；关联事件：`[事件] Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏.md`） ｜ 包名 `com.standhave03`（`targetSdk=28`） ｜ 原生加载库 `libdkbfWjqXt.so` ｜ 加密载荷 `res/raw/pdledcnq`（459,328 字节，熵值 `8.0`） ｜ 自有引导页 `com.standhave03.p069f` ｜ 高危权限 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`（实测 AndroidManifest 共声明 32 项权限） ｜ SHA-256 `144cb58badccd0d201ef6b9befef75f7a2860cf6b978b14d9acf9b77a6a3fdfb` ｜ 样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_144cb58badccd0d2.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 Google Play 启动、原生脱壳与电池优化双连逼宫

* **行为序列与强迫交互**：
  1. 样本将应用名与无障碍服务名统一伪装为 `Google Play`（包名为 `com.standhave03`）。启动时由原生库 `libdkbfWjqXt.so` 在 `Application#attachBaseContext` 内存解密 `res/raw/pdledcnq`（`459,328` 字节，熵值 `8.0`）并动态加载核心代码。
  2. 脱壳后样本首先拉起引导页 `p069f` 并常驻顶部通知 `"Enable service / Google Play"`，同时向系统请求忽略电池优化（`com.android.settings/RequestIgnoreBatteryOptimizations`，4 元素 / 185 字符），中央弹出 `"Let app always run in background?"` 并附带居中提示 `"Enable Google Play service"`。
  3. **拒权立刻重弹逼宫（Step 1 → Step 2）**：在真机测试中点击 `Deny` 拒绝后台常驻后，样本不允许跳过，Step 2 立刻再次弹出完全相同的 `"Let app always run in background?"` 系统弹窗，直至用户点击 `Allow` 放行电池优化白名单方可推进。
* **真实诱骗原话 / 界面文案**：

> **【前置电池优化弹窗、Toast 与顶部常驻通知文案】**
> * `"Let app always run in background?"`（中文直译：“允许应用始终在后台运行吗？”）
> * `"Allowing Google Play to always run in the background may reduce battery life."`（中文直译：“允许 Google Play 始终在后台运行可能会缩短电池续航。”）
> * `"You can change this later from Settings > Apps & notifications."`（中文直译：“您稍后可以在‘设置 > 应用和通知’中更改此设置。”）
> * `"Enable Google Play service"`（中文直译：“启用 Google Play 服务”——居中 Toast 提示）
> * `"Enable service"` / `"Google Play"`（中文直译：“启用服务 / Google Play”——顶部常驻通知横幅）

![阶段 1 实景（本机实拍）：Step 1 高清单帧实采，背景为 `p069f` 无障碍引导页，顶部悬停 `"Enable service / Google Play"` 通知，前景弹出 `"Let app always run in background?"` 系统对话框（含 `Deny` 与 `Allow`）及居中提示 `"Enable Google Play service"`](../../../../assets/samples/android/144cb58badcc_raw_frame.png)

#### 阶段 2：零文本密度视觉引导页（ViewTree 隐身诱导）

* **行为序列与强迫交互**：
  1. 放行电池优化后，流程进入样本自有引导 Activity `com.standhave03/com.standhave03.p069f`。
  2. 该页面在首帧 Android View 布局树中仅存在 `1` 个容器元素、`0` 个可读文本字符（`元素数=1, 文本密度=0`），完全隐身于传统 ViewTree 文本抓取；但画面上实际清晰渲染了 `"Enable Accessibility Service"`、`"• Find 'Google Play'"`、`"• Set switch ON"` 与蓝色 `"Open Settings"` 按钮（点击坐标 `[628, 692]` 触发跳转），同时顶部继续驻留 `"Enable service / Google Play"` 通知横幅。
* **真实诱骗原话 / 界面文案**：

> **【`p069f` 引导页视觉渲染文案（首帧 ViewTree 文本密度为 0）】**
> * `"Enable Accessibility Service"`（中文直译：“启用无障碍服务”）
> * `"• Find 'Google Play'"`（中文直译：“• 找到 'Google Play'”）
> * `"• Set switch ON"`（中文直译：“• 将开关设为开启”）
> * `"Open Settings"`（中文直译：“打开设置”）

#### 阶段 3：系统无障碍列表与服务详情页“保护您的设备”诱导

* **行为序列与强迫交互**：
  1. 点击 `Open Settings` 后直接跳入系统无障碍设置页（`com.android.settings/Settings$AccessibilitySettingsActivity`，32 元素 / 210 字符，触发无障碍设置跳转 Hook），顶部通知栏仍持续显示 `"Enable service / Google Play"`。
  2. 在系统 `DOWNLOADED APPS` 列表中，恶意服务以官方商店图标与名称 `Google Play (Off)` 伪装呈现。
  3. 进入服务详情页后，界面展示 `Use Google Play` 开关与 `Google Play shortcut (Hold volume keys)`，下方服务说明直接以“保护您的设备”为借口诱导用户开启无障碍。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务详情页描述文案】**
> * `"Enable this service to protect your device."`（中文直译：“启用此服务以保护您的设备。”——静态 `res/xml` 与真机详情页核验一致）

#### 阶段 4：无障碍拒权回退死循环（`RELAUNCHED_LURE_DIALOG`）与远控接管

* **行为序列与强迫交互**：
  1. 在真机拒权测试中，模拟拒绝无障碍并按 Back 返回后，样本在 `+2.0s`、`+5.5s`、`+10.5s` 持续强行抢占前台并重拉同一 `p069f` 诱导页（此时页面可读文本为 `Enable Accessibility Service / • / Find / 'Google Play' / Set switch ON / Open Settings`，底部附带 `"Enable Google Play service"` 提示，探针结论：`RELAUNCHED_LURE_DIALOG`），同时通知栏持续挂出 `"Enable service / Google Play"` 催权横幅，彻底封堵退出路径。
  2. 一旦用户被迫授予无障碍权限，恶意服务即可结合全局通配监听、`canRetrieveWindowContent=True`、`canPerformGestures=True` 及设备管理器、短信收发权限实施静默控制与金融覆盖窃密。
* **真实诱骗原话 / 界面文案**：

> **【拒权返回重拉 `p069f` 界面文案】**
> * `"Enable Accessibility Service"` / `"• Find 'Google Play'"` / `"• Set switch ON"` / `"Open Settings"`（中文直译：“启用无障碍服务 / 找到 'Google Play' / 将开关设为开启 / 打开设置”）
> * `"Enable Google Play service"`（中文直译：“启用 Google Play 服务”——底部提示文案）
> * `"Enable service"` / `"Google Play"`（中文直译：“启用服务 / Google Play”——顶部常驻通知横幅）

![阶段 1-4 实景（本机实拍）：真机 10 帧 UTG 完整轨迹，依次呈现 Step 1 电池优化弹窗点 `Deny` 无效、Step 2 同弹窗逼宫点 `Allow`、Step 3 零文本密度 `p069f` 引导页（点击 `Open Settings`）、Step 4 系统无障碍列表（`Google Play Off`）与详情页（`"Enable this service to protect your device."`），以及拒权返回 `+2.0s`、`+10.5s` 反复重拉诱导页的死循环](../../../../assets/samples/android/144cb58badcc_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **极简加载桩与原生壳高熵密文**：
  * APK 内仅含 `1` 个未加壳标准 `classes.dex`（大小仅 `7,392` 字节，无商用加壳特征），静态 DEX 对 `accessibility`、`startActivity`、`com.android.settings` 等关键字**零命中**。
  * 原生库 `libdkbfWjqXt.so` 在 `Application#attachBaseContext` 阶段内存解密 `res/raw/pdledcnq`（`459,328` 字节，信息熵 `8.0`，16 字节块零重复），实现运行期动态破壳加载。
* **Manifest 静态权限与无障碍能力位**：
  * `AndroidManifest.xml` 实测共声明 `32` 项权限，明文命中：`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`。
  * 应用名与无障碍服务名均复用 `@string/a="Google Play"`；静态无障碍服务描述明文为 `"Enable this service to protect your device."`；静态能力位为全局通配监听、`canRetrieveWindowContent=true`、`canPerformGestures=true`。
* **ViewTree 零文本密度（OCR 盲区）对抗**：
  * `com.standhave03/com.standhave03.p069f` 首帧诱导页在 Android 控件树中仅暴露 `1` 个容器节点、`0` 字符文本（`node_count=1, text_density=0`），将实际诱导图文与按钮渲染于画布/WebView 内，使纯依赖 ViewTree 文本抓取的静态或轻量检测出现盲区，需结合视觉/OCR 识别。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为 MalwareBazaar 实测样本（`MB_107`）本地独立逆向档案，原始档案未附外部网页报告 URL（归属事件参考：[Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏](../../08_%E5%A4%9A%E9%98%B6%E6%AE%B5%E5%AD%90%E5%8C%85%E9%87%8A%E6%94%BE%E6%88%96%E5%90%8E%E5%8F%B0%E6%94%B9%E5%90%8D%E8%BF%9B%E7%A8%8B%E7%B4%A2%E6%9D%83/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5B%E4%BA%8B%E4%BB%B6%5D%20Octo2%E4%B8%8EChameleon%E4%B8%8EZombinder%E5%8F%97%E9%99%90%E8%AE%BE%E7%BD%AE%E7%BB%95%E8%BF%87%E5%8F%8A%E9%99%8D%E7%BA%A7%E9%94%81%E5%B1%8F.md)）
* **真实下载样本**：
  * 完整 SHA-256：`144cb58badccd0d201ef6b9befef75f7a2860cf6b978b14d9acf9b77a6a3fdfb`
  * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_144cb58badccd0d2.apk`
  * 本地原落盘样本：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Octo__144cb58bad.apk`
