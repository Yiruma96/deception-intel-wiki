# [sample] Coper 家族 `com.nameown12` 仿冒 Chrome 无界面直跳无障碍及 `Servisileri` 拼写指纹样本（`fd1b4b38`）

* **攻击类型**：高危权限诱导 / Android 银行与短信拦截木马（仿冒 Google Chrome 浏览器、透明无界面直跳无障碍设置、WebView JS 桥触发授权及土耳其语诱导文案）
* **活跃时间与地区**：2025 年收录于本地实测在野样本池 · 诱导通知与底部提示使用土耳其语（面向土耳其语用户），系统权限框与引导页标题为英文；具体感染量与涉案金额未披露
* **涉事软件与样本**：
  * **伪装应用**：`Chrome`（仿冒 Google Chrome 浏览器，资源 `@string/a="Chrome"`）
  * **包名与文件体积**：`com.nameown12`（`349,508` 字节，未加壳 5 个 DEX 共 `566,684` 字节）
  * **恶意家族**：`Coper`（同时存在与同池 Octo 样本一字不差的土耳其语错拼指纹 `Servisileri`，提示复用同一土耳其语加壳构建器）
  * **声明高危权限与组件**：Manifest 声明 35 项权限，明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`
  * **混淆组件命名**：含大量单字母及随机命名 Activity / Service（如 `tdwjlrqtqhhauqf`、`zreuctkootj`、`p041j`、`p042g`、`p045f`、`p075f` 等）
  * **SHA-256 哈希**：`fd1b4b38899ce7f0c377df7e37a4d15c8e6d6f17c35873804bf93390bbc2c131`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper_fd1b4b38899ce7f0.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 Chrome 侧载与高危权限声明

* **行为序列与强迫交互**：
  1. 攻击者将木马包名命名为 `com.nameown12`，将桌面图标显示名与无障碍服务名称共同设置为 `@string/a="Chrome"`，以官方 Google Chrome 浏览器名义诱导侧载安装。
  2. 启动器 Activity 配置 `excludeFromRecents`，使其运行后不留存于系统最近任务列表中，同时利用同名 Chrome 图标与系统原生 Chrome 并存制造视觉混淆。
* **真实诱骗原话 / 界面文案**：原文未披露安装前分发页面的具体引流文案，应用名称与无障碍服务名称均伪装为「`Chrome`」。

#### 阶段 2：冷启动请求通话与短信权限并常驻土耳其语通知

* **行为序列与强迫交互**：
  1. 应用冷启动后（真机 UTG 实测 Step 1–2 `GrantPermissionsActivity`），以「`Chrome`」名义连续弹出系统权限对话框，先后请求拨打和管理电话权限、发送和查看短信权限（实测点击 `Allow` 放行）。
  2. 随后通知栏顶部持续挂起伪装为「`Chrome`」的土耳其语通知横幅「`Servisileri etkinleştirin`」，即便用户回到桌面或误点击打开系统内置的真实 Chrome 浏览器（Step 3–4 `FirstRunActivity` 显示 `"Welcome to Chrome"` 欢迎页），该仿冒通知仍常驻顶部持续催促。
* **真实诱骗原话 / 界面文案**：

> **【运行期系统权限弹窗与常驻通知文案（本机真机 UTG 实拍原文）】**
> * 通话权限弹窗：`"Allow Chrome to make and manage phone calls?"`（允许 Chrome 拨打和管理电话吗？），按钮 `"Allow"` / `"Deny"`
> * 短信权限弹窗：`"Allow Chrome to send and view SMS messages?"`（允许 Chrome 发送和查看短信吗？），按钮 `"Allow"` / `"Deny"`
> * 顶部常驻通知横幅（土耳其语，含错拼指纹 `Servisileri`）：`"Servisileri etkinleştirin"` / `"Chrome"`（请启用服务 / Chrome）

#### 阶段 3：透明探测跳转与全屏引导页 `p041j` 诱开无障碍服务

* **行为序列与强迫交互**：
  1. 在用户停留在桌面及应用列表期间（UTG Step 5–7），恶意应用在后台连续触发透明无界面组件探针（`p075f`、`p045f`），静态尝试跳转到恶意引导或系统设置界面。
  2. 进入引导页 `p041j` 后（UTG Step 8，随后跳转 `p042g`），界面在顶部保留「`Servisileri etkinleştirin / Chrome`」通知的同时，向用户展示「`Enable Accessibility Service`」分步提示及蓝色「`Open Settings`」按钮，并辅以 WebView JS 桥与 `setClassName` 直跳机制引导进入系统无障碍设置开启开关；底部同步显示土耳其语催促语「`Lütfen Chrome ayarını etkinleştirin`」。
* **真实诱骗原话 / 界面文案**：

> **【端内无障碍引导页 `p041j` 文案（本机真机 UTG 实拍原文）】**
> * 引导页主标题：`"Enable Accessibility Service"`（启用无障碍服务）
> * 分步操作指示：`• Find 'Chrome'`（找到 ‘Chrome’）、`• Set switch ON`（将开关设为开启）
> * 跳转按钮：`"Open Settings"`（打开设置）
> * 底部提示（土耳其语）：`"Lütfen Chrome ayarını etkinleştirin"`（请启用 Chrome 设置）

![阶段 3 实景（本机实拍）：`Coper` `fd1b4b38` 真机 UTG 8 步流转实景，展示系统通话/短信权限弹窗、常驻 `"Servisileri etkinleştirin / Chrome"` 通知横幅、混入真实 Chrome 欢迎页后由 `p041j` 弹出 `"Enable Accessibility Service"` 与 `"Open Settings"` 引导界面](../../../../assets/samples/android/fd1b4b38899c_utg_storyboard.png)

#### 阶段 4：获权后读屏、模拟点击与设备管理防卸载（静态能力边界）

* **行为序列与强迫交互**：
  1. 本次真机自动化跑测未在系统无障碍页完成开关授予，但经本地 APK 字节逆向确认，样本内完整包含 `AccessibilityService`、`AccessibilityNodeInfo`、`MediaProjection` 与 `BIND_DEVICE_ADMIN` 能力，获权后可由加密指令驱动读取屏幕内容、执行模拟点击与 `GLOBAL_ACTION` 导航，并结合短信权限窃取验证码、利用设备管理器阻止卸载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段进一步界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳多 DEX 与高危组件明文命中**：本地 ZIP/AXML/DEX 确定性取证核验确认 APK 未加商用壳，包含 5 个明文可读 `DEX` 文件（总计 `566,684` 字节）；`AndroidManifest.xml` 共声明 35 项权限，明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`。
* **无界面直跳与 WebView JS 桥**：采用透明无界面 Activity 冷启动调用 `setClassName` 直接跳转系统无障碍设置页，并辅以全屏 WebView JS 桥接按钮触发跳转及后台/通知重拉机制。
* **跨家族同源拼写指纹（`Servisileri`）**：样本将其无障碍服务说明及顶部通知栏文案改为土耳其语，并共同将土耳其语“服务（Servisleri）”错拼为「`Servisileri`」——该拼写错误与同实测池中 `Octo` 家族样本一字不差，实证 `Coper` 与 `Octo` 在该时期复用了同一套土耳其语加壳构建器。
* **随机命名与任务隐藏**：启动器 Activity 设置 `excludeFromRecents` 隐藏最近任务；组件层存在大量单字母混淆类名及随机命名 Activity/Service（如 `tdwjlrqtqhhauqf`、`zreuctkootj` 等）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实测在野样本的真机 UTG 与静态取证个案剖析，未单独绑定外部网页报道 URL。
* **真实下载样本**：
  * SHA-256：`fd1b4b38899ce7f0c377df7e37a4d15c8e6d6f17c35873804bf93390bbc2c131`
  * 本地归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper_fd1b4b38899ce7f0.apk`
