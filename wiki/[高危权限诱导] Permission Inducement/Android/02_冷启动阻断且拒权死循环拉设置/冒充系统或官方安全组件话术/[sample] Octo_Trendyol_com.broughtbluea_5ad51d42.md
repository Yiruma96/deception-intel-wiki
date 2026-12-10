# [sample] Octo（com.broughtbluea / 5ad51d42）伪装土耳其电商 Trendyol 与原生壳加密载荷及拒权死循环逆向剖析

* **攻击类型**：高危权限诱导 · 仿冒知名电商应用诱骗开启 Android 无障碍服务（Accessibility Service）与全手势控屏权限
* **活跃时间与地区**：2023 年在野捕获 · 面向土耳其语受众（仿冒土耳其电商平台 Trendyol，通知与服务描述均为土耳其语）· 单包真机 UTG 实测复现共 3 节点 / 6 边，共 8 帧完整轨迹（0 截断），拒权探测结论为 `RELAUNCHED_LURE_DIALOG`
* **涉事软件与样本**：伪装应用名 `Trendyol` ｜ 恶意家族 `Octo`（关联事件：`[事件] Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏.md`） ｜ 包名 `com.broughtbluea` ｜ 入口类 `com.broughtbluea.APwoLfGyla` ｜ 原生加载库 `lib/arm64-v8a/libcssjZnypW.so`（四架构多 ABI） ｜ 加密载荷 `res/raw/pxcpq`（约 460 KB，熵值 8.0） ｜ 无障碍服务 `com.broughtbluea.p089v`（配置 `res/xml-v22/azdtksinpsmuu.xml`） ｜ 高危权限 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`CALL_PHONE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WRITE_SETTINGS` ｜ SHA-256 `5ad51d421227bc9976e9e9cdb9c37b6461a82e60efe0591a7a7014ec8e1f0379` ｜ 样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_5ad51d421227bc99.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒电商 Trendyol 与原生壳内存解密二阶段载荷

* **行为序列与强迫交互**：
  1. 样本以土耳其主流电商平台 `Trendyol` 作为应用名与图标进行伪装（包名为 `com.broughtbluea`，外层包体积仅 `669,952` 字节）。
  2. 冷启动时，`com.broughtbluea.APwoLfGyla#attachBaseContext` 调用多架构原生库 `libcssjZnypW.so`（含 `arm64-v8a` 等 4 个 ABI）解密 `res/raw/pxcpq` 中 460 KB 熵值达 `8.0` 的加密二阶段载荷并在内存中加载运行。
  3. 载荷就绪后，系统通知栏立即常驻土耳其语“请启用服务”通知横幅 `"Servisi etkinleştirin / Trendyol"`，并在前台弹出引导页 `p014i`。
* **真实诱骗原话 / 界面文案**：

> **【仿冒应用名与常驻通知横幅文案】**
> * `"Trendyol"`（伪装土耳其电商平台名称）
> * `"Servisi etkinleştirin"` / `"Trendyol"`（中文直译：“请启用服务 / Trendyol”——顶部常驻通知横幅文案）

#### 阶段 2：应用内 `p014i` 英文引导页与土耳其语 Toast 协同催促

* **行为序列与强迫交互**：
  1. `p014i` 引导页以英文分步列表提示受害者查找 `'Trendyol'` 并打开开关，中央放置蓝色 `Open Settings` 跳转按钮。
  2. 界面下方同步弹出土耳其语提示条 `"Lütfen Trendyol ayarını etkinleştirin"`，配合顶部土耳其语通知横幅督促受害者点击 `Open Settings` 跳转系统设置。
* **真实诱骗原话 / 界面文案**：

> **【应用内 `p014i` 引导页与 Toast 催权文案】**
> * `"Enable Accessibility Service"`（中文直译：“启用无障碍服务”）
> * `"• Find 'Trendyol'"`（中文直译：“• 找到 'Trendyol'”）
> * `"• Set switch ON"`（中文直译：“• 将开关设为开启”）
> * `"Open Settings"`（中文直译：“打开设置”——引导跳转按钮）
> * `"Lütfen Trendyol ayarını etkinleştirin"`（中文直译：“请启用 Trendyol 设置”——底部提示条文案）

![阶段 2 实景（本机实拍）：`p014i` 引导页单帧高清画面，顶部悬停土耳其语通知 `"Servisi etkinleştirin / Trendyol"`，正文显示 `"Enable Accessibility Service"`、`"Find 'Trendyol'"`、`"Set switch ON"` 与 `"Open Settings"` 按钮，下方出现土耳其语提示 `"Lütfen Trendyol ayarını etkinleştirin"`](../../../../assets/samples/android/5ad51d421227_raw_frame.png)

#### 阶段 3：系统无障碍列表与服务详情页诱导开关授权

* **行为序列与强迫交互**：
  1. 点击 `Open Settings` 后直接跳入系统无障碍列表页，顶部通知栏仍持续驻留 `"Servisi etkinleştirin / Trendyol"`；`DOWNLOADED APPS` 列表中显示带有 Trendyol 橙色图标的 `Trendyol` 条目（初始状态为 `Off`）。
  2. 用户点入服务详情页后，系统呈现 `Use Trendyol` 开关与 `Trendyol shortcut (Hold volume keys)`，下方显示拼写略显粗糙的土耳其语服务说明 `"Erişebilirlik Servisileri Etkinleştirme"`。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务详情页描述文案】**
> * `"Erişebilirlik Servisileri Etkinleştirme"`（中文直译：“启用无障碍服务”——`res/xml-v22/azdtksinpsmuu.xml` 中硬编码的土耳其语说明，原文存在拼写误差）

#### 阶段 4：拒权返回死循环（`RELAUNCHED_LURE_DIALOG`）与全手势/短信接管

* **行为序列与强迫交互**：
  1. 在真机 UTG 拒权实测中，拒绝授权返回后应用停留在 `p014i` 引导页；在返回后 `+2.0s` 与 `+10.5s` 探测窗口内，恶意应用连续反复重拉同一 `p014i` 引导界面（探针结论：`RELAUNCHED_LURE_DIALOG`），且顶部 `"Servisi etkinleştirin / Trendyol"` 通知横幅持续驻留不散，形成不授权无法退出的压迫闭环。
  2. 无障碍配置声明 `canRetrieveWindowContent=True`、`canPerformGestures=True` 及全局通配事件监听（`eventTypes=0xFFFFFFFF`），并结合设备管理器（`BIND_DEVICE_ADMIN`）、短信收发（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`）、通话（`CALL_PHONE`）与写系统设置（`WRITE_SETTINGS`）权限在获权后实施设备接管与短信截获。
* **真实诱骗原话 / 界面文案**：

> **【拒权返回重弹引导页文案】**
> * `"Servisi etkinleştirin"` / `"Trendyol"`（中文直译：“请启用服务 / Trendyol”）
> * `"Enable Accessibility Service"` / `"• Find 'Trendyol'"` / `"• Set switch ON"` / `"Open Settings"`（中文直译：“启用无障碍服务 / 找到 'Trendyol' / 将开关设为开启 / 打开设置”）

![阶段 3-4 实景（本机实拍）：真机 8 帧 UTG 完整轨迹，依次记录 `p014i` 引导页、系统无障碍列表页（橙色 Trendyol 图标显示 `Off`）、服务详情页（含 `"Erişebilirlik Servisileri Etkinleştirme"` 文案），以及拒权返回后 `+2.0s` 与 `+10.5s` 反复重拉引导页的死循环](../../../../assets/samples/android/5ad51d421227_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **加壳与原生解密架构**：
  * 外层 APK 仅 `669,952` 字节，仅含 `1` 个 `classes.dex`，命中 `npmanager` 壳特征，并打包了 4 个 ABI 的原生加载库 `libcssjZnypW.so`（含 `lib/arm64-v8a/libcssjZnypW.so`）。
  * 启动入口 `com.broughtbluea.APwoLfGyla#attachBaseContext` 调用 `libcssjZnypW.so` 在运行期解密 `res/raw/pxcpq`（约 `460 KB`，熵值 `8.0`），规避纯静态 DEX 关键字扫描。
* **隐蔽资源目录与无障碍能力位**：
  * 无障碍服务 `com.broughtbluea.p089v` 将配置文件隐藏于版本限定目录 `res/xml-v22/azdtksinpsmuu.xml`，静态声明：`eventTypes=0xFFFFFFFF`（全局通配监听，未限定 `packageNames`）、`canRetrieveWindowContent=True`、`canPerformGestures=True`、`isAccessibilityTool=False`，服务说明文本为 `"Erişebilirlik Servisileri Etkinleştirme"`。
  * 共现高危权限命中：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`CALL_PHONE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WRITE_SETTINGS`。
* **静态与动态分析边界**：
  * 因外层受 `npmanager` 壳及 `libcssjZnypW.so` 保护，静态文本与 UI 覆盖层细节在未脱壳前不可见，具体远控及页面诱导结构需通过真机动态运行还原。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为单包本地实样独立逆向档案，原始档案未附外部网页报告 URL（归属事件参考：[Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏](../../08_%E5%A4%9A%E9%98%B6%E6%AE%B5%E5%AD%90%E5%8C%85%E9%87%8A%E6%94%BE%E6%88%96%E5%90%8E%E5%8F%B0%E6%94%B9%E5%90%8D%E8%BF%9B%E7%A8%8B%E7%B4%A2%E6%9D%83/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5B%E4%BA%8B%E4%BB%B6%5D%20Octo2%E4%B8%8EChameleon%E4%B8%8EZombinder%E5%8F%97%E9%99%90%E8%AE%BE%E7%BD%AE%E7%BB%95%E8%BF%87%E5%8F%8A%E9%99%8D%E7%BA%A7%E9%94%81%E5%B1%8F.md)）
* **真实下载样本**：
  * 完整 SHA-256：`5ad51d421227bc9976e9e9cdb9c37b6461a82e60efe0591a7a7014ec8e1f0379`
  * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_5ad51d421227bc99.apk`
  * 本地原落盘样本：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Octo__5ad51d4212.apk`
