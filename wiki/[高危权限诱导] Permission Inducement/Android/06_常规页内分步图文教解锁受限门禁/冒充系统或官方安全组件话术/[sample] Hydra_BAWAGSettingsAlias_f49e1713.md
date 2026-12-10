# [sample] Hydra_BAWAGSettingsAlias_f49e1713：仿奥地利 BAWAG 安全组件与休眠系统 Settings 别名诱开无障碍及关闭 Play Protect

* **攻击类型**：Android 银行覆盖层木马（Banking Overlay Trojan）· 仿冒奥地利 BAWAG 银行安全组件、系统 `Settings` 图标别名及 Google Play Protect 页面，以冷启动四步图文向导诱开零描述无障碍服务并实施跨应用覆盖与防卸载驻留
* **活跃时间与地区**：2023 年在野捕获（来源池：`MalwareBazaar_2022_2026`） · 主要针对奥地利移动网银用户（仿冒奥地利 `BAWAG` 银行；交互文案采用英文界面，并内置针对小米与三星机型的悬浮窗授权分支） · 定量指标：本档案为单包实样静态逆向与真机 UTG 复现记录（原文未披露全网统一发案数与涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`Hydra`
  * **仿冒应用与多重身份别名**：桌面显示名 `BAWAG Security`（仿冒奥地利 BAWAG 银行）；`res/values/strings.xml` 内 `app_name` 资源为 `GoogleReader`；无障碍引导文案自称 `Portal service`；预埋休眠 `activity-alias` 与 `LockerActivity` 伪装系统原生 `Settings`（配系统齿轮图标 `@drawable/ic_settings_main`）；设备管理器接收器以 `"Google - do not disable this app"` 冒充 Google 组件
  * **涉案包名与体积**：`com.digpbzgcd.pelnoisux`（APK 体积 `4,895,531` 字节；含外层未加壳 `classes.dex` 及 `MultidexPacker` 分阶段加密载荷 `assets/yi8gGhj/GahijUfed1.88a` 2.24 MB 与 `GahijUfed2.88a` 420 KB）
  * **高危权限与系统组件**：`AndroidManifest.xml` 共声明 `34` 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`（`com.digpbzgcd.pelnoisux.bot.components.injects.system.InjAccessibilityService`，配置 `res/xml/opdbpdfhlirtlw.xml`）、`BIND_DEVICE_ADMIN`（`HelperAdmin$MyHomeReceiver`）、通知监听服务 `NLService`、伪桌面 `LockerActivity`（注册 `HOME` category）、`SYSTEM_ALERT_WINDOW`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`、`WRITE_SETTINGS`；包内另含 1 份内嵌 HTML/JS 资产及掩护性噪声资源（`assets/mapboxjs.html`、`assets/CODEOWNERS`）
  * **完整 SHA-256**：`f49e1713594da76ab2beb1aee8d31edf634737273b711fd6519137b1a39f8016`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hydra_f49e1713594da76a.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多重身份投递与冷启动透明宿主拦截

* **行为序列与强迫交互**：
  1. 样本以 `BAWAG Security` 作为桌面显示名称与红底白菱形标识仿冒奥地利 BAWAG 银行安全组件进行分发。
  2. 用户点击桌面图标触发 `MainActivity`（声明为 `Theme.Translucent.NoTitleBar.Fullscreen` 且 `excludeFromRecents="true"`）后，装载器 `com.beans.kaspo.g` 先通过反射替换 `Application` 动态解密加载 `assets/yi8gGhj/GahijUfed1.88a` 与 `GahijUfed2.88a` 中的核心载荷，随后经透明全屏的 `bot.PermissionsActivity` 串行发起短信、通讯录、电话、悬浮窗、安装未知应用及忽略电池优化等运行时权限申请，并立即进入无障碍引导流程，全程不提供取消或跳过出口。
* **真实诱骗原话 / 界面文案**：

> **【桌面启动名称与内部资源标识（Manifest / `strings.xml`）】**
> * 桌面显示名：`"BAWAG Security"`
> * 资源 `app_name`：`"GoogleReader"`

#### 阶段 2：冷启动不可跳过四步无障碍图文教学与机型定制悬浮指引

* **行为序列与强迫交互**：
  1. 权限申请完成后，应用冷启动直弹原生无障碍引导页（展示 `BAWAG` 红底白菱形图标），以“必须开启无障碍功能才能使最新版 BAWAG Security 正常工作”为由，按 Step 1 至 Step 4 列出前往系统设置开启无障碍开关的操作路径，底部仅提供单一蓝色 **`GO TO SETTINGS`** 按钮，无任何取消、跳过或稍后再说按钮。
  2. 点击 **`GO TO SETTINGS`** 后触发系统无障碍设置页跳转；同时系统顶部通知栏驻留提示横幅持续复述诱导话术。若检测到目标设备为小米或三星机型，引导文案还将第 2/3 步替换为要求授予后台弹出窗口或「显示在其他应用上层」（`Appear on top`）悬浮窗权限的定制引导。
* **真实诱骗原话 / 界面文案**：

> **【冷启动四步无障碍引导页原话（`res/values/strings.xml` 及真机实拍）】**
> * 引导主语：`"In order for the latest version of BAWAG Security to work, you will need to enable accessibility. Please follow the steps below:"`（“为了让最新版 BAWAG Security 正常工作，您需要开启无障碍功能。请按以下步骤操作：”）
> * 分步指令（`instruction_step_1..4`）：
>   * `"Step 1 - Go to “Settings”"`（“步骤 1 - 打开‘设置’”）
>   * `"Step 2 - Open “Accessibility”"`（“步骤 2 - 打开‘无障碍’”）
>   * `"Step 3 - Open “Installed Services”"`（“步骤 3 - 打开‘已安装的服务’”）
>   * `"Step 4 - Turn “BAWAG Security” on"`（“步骤 4 - 打开‘BAWAG Security’”）
> * 单一跳转按钮（`instruction_button_activate`）：`"GO TO SETTINGS"`（“前往设置”）
> * 跳设置前后提示语（`acc_message` / `check_in_services_message`）：`"Please enable Portal service under Accessibility settings"`（“请在无障碍设置中启用 Portal 服务”） / `"Check in 'Downloaded Services' list: BAWAG Security"`（“请在‘已下载的服务’列表中查看：BAWAG Security”）
>
> **【小米 / 三星机型定制悬浮窗引导原话（`res/values/strings.xml`）】**
> * `"Allow pop-up windows for the correct application work:"`（“为让应用正常工作，请允许弹出窗口：”）
> * `"Step 2 - Allow to display pop-up windows from background mode"`（“步骤 2 - 允许从后台模式弹出窗口”）
> * `"Step 2 - Give permission to \"Appear on top\""`（“步骤 2 - 授予‘显示在其他应用上层’权限”）

![阶段 2 实景（本机实拍）：Hydra 仿 BAWAG Security 样本 f49e1713 冷启动四步无障碍引导原帧画面，展示仿冒图标、Step 1–4 指引及唯一蓝色 GO TO SETTINGS 按钮](../../../../assets/samples/android/f49e1713594d_raw_frame.png)

#### 阶段 3：系统无障碍零描述裸开关欺骗与拒权残留诱导

* **行为序列与强迫交互**：
  1. 在 Android 系统无障碍列表（`DOWNLOADED APPS`）与服务详情页中，`InjAccessibilityService` 刻意不声明 `android:label` 与 `android:description` 且设置 `settingsActivity=""`，导致列表项直接回退显示为银行伪装名 `BAWAG Security`，详情页下方显示 **`No description provided.`**（未提供描述），彻底隐藏其屏幕读取、手势注入与按键过滤能力。
  2. 真机 UTG 实测中，开启开关时系统弹出高危权限警告框询问是否允许 `BAWAG Security` 完全控制设备（`Allow` / `Deny`）；测试点击 **`Deny`** 拒绝授权并返回桌面后，应用虽未强行死锁跳回，但顶部通知横幅仍在持续驻留显示诱导文案，同时桌面底部弹出 Toast 提示用户检查「已下载的服务」列表中的 `BAWAG Security`。
* **真实诱骗原话 / 界面文案**：

> **【拒权返回桌面后的持续提示文案（真机实拍）】**
> * 顶部常驻通知横幅：`"BAWAG Security / In order for the latest version of BAWAG Security to wo.."`
> * 桌面底部 Toast 提示：`"Check in 'Downloaded Services' list: BAWAG Security"`（“请在‘已下载的服务’列表中查看：BAWAG Security”）

![阶段 3 实景（本机实拍）：Hydra 样本 f49e1713 真机 UTG 8 帧全链路流转图，完整记录从 PermissionsActivity 跳转系统无障碍列表、No description provided. 裸开关详情页、系统完全控制弹窗点击 Deny 到返回桌面保留通知横幅与 Toast 的过程](../../../../assets/samples/android/f49e1713594d_utg_storyboard.png)

#### 阶段 4：电池优化白名单与伪 Play Protect 关盾诱导

* **行为序列与强迫交互**：
  1. 在同一引导及权限收割链路中，样本向用户推送忽略电池优化（`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）指引，并展示高仿 Google Play Protect 界面的原生页面（对应 `services_playProtect*` 等资源键）。
  2. 该伪造页面以“安装安全更新前必须关闭‘扫描设备’选项”为由恐吓受害者，诱导点击伪造页面上的 `turn off` 按钮关闭系统安全扫描防护，同时在界面中内置高仿系统应用详情页的 `Uninstall`、`Stop` 与 `Ok` 控件干扰用户判断。
* **真实诱骗原话 / 界面文案**：

> **【电池白名单与伪 Play Protect 关盾页原话（`res/values/strings.xml`）】**
> * 电池白名单指引（`enable_control_battery_usage`）：`"Enable control over your battery usage. Press 'Activate' button in the next window"`（“启用电池用量控制。请在下一窗口点击‘激活’按钮”）
> * 关盾恐吓话术（`enablePlayProtect_message`）：`"To install Security update you must disable 'Scan device' option!"`（“要安装安全更新，您必须关闭‘扫描设备’选项！”）
> * 伪 Play Protect 界面元素（`services_playProtectCheckApps` 等）：`"Play Protect"` / `"Scan device for"` / `"protection?"` / `"turn off"` / `"Uninstall"` / `"Stop"` / `"Ok"`

#### 阶段 5：获权后系统「Settings」齿轮图标驻留、防撤权与凭据收割

* **行为序列与强迫交互**：
  1. 一旦获得无障碍服务与设备管理器权限，`HelperAdmin$MyHomeReceiver` 在系统设备管理器列表中展示 `"Google - do not disable this app"` 劝阻受害者停用或卸载。
  2. 样本预埋休眠的 `activity-alias`（`label="Settings"`、`icon=@drawable/ic_settings_main`、`enabled="false"`）及注册了 `HOME` category 的 `LockerActivity`（`label="Settings"`），可在感染后动态启用，将桌面图标与名称替换为系统原生的「Settings」齿轮图标长期驻留，逃避用户排查。
  3. 获权后的 `InjAccessibilityService`（具备全局通配监听、窗口内容读取、手势模拟与按键事件过滤能力）配合 `NLService` 通知监听与短信读取权限，在后台执行跨应用界面覆盖、银行凭据窃取与一次性交易验证码拦截（具体运行时覆盖层下发逻辑位于加密载荷内）。
* **真实诱骗原话 / 界面文案**：

> **【设备管理器防停用伪装文案（`res/values/strings.xml` / `AndroidManifest.xml`）】**
> * 设备管理器标签与描述（`@string/do_not_disable`）：`"Google - do not disable this app"`（“Google - 请勿禁用此应用”）

---

### 真实样本静态逆向与代码对抗特征

* **无障碍服务全权配置与零描述隐匿（`res/xml/opdbpdfhlirtlw.xml`）**：
  * Manifest 声明无障碍服务 `com.digpbzgcd.pelnoisux.bot.components.injects.system.InjAccessibilityService`，绑定的 `res/xml/opdbpdfhlirtlw.xml` 开启 `typeAllMask`、`canRetrieveWindowContent=true`、`canPerformGestures=true`、`canRequestFilterKeyEvents` 及 `flagRequestTouchExplorationMode`，未限定 `packageNames`（全局通配监听）；同时刻意留空 `android:description` 与 `android:label` 并设 `settingsActivity=""`，使系统无障碍详情页完全不展示风险说明与配置入口。
* **多别名桌面伪装与设备管理器对抗**：
  * `AndroidManifest.xml` 声明了 `MainActivity`、`MainActivity2` 及休眠的 `activity-alias`（`android:label=@string/alternative_app_name` 解析为 `"Settings"`、`android:icon=@drawable/ic_settings_main`、`android:enabled="false"`）；另有带 `HOME` category 的 `bot.components.locker.LockerActivity`（`label="Settings"`）以及广播优先级 `priority=999`、监听 `BOOT_COMPLETED` / `USER_PRESENT` / `SCREEN_ON` 的 `PeriodicJobReceiver`。
  * `bot.HelperAdmin$MyHomeReceiver` 绑定 `BIND_DEVICE_ADMIN`，其 `android:label` 与 `android:description` 均指向 `@string/do_not_disable`（`"Google - do not disable this app"`）。
* **分阶段加密载荷与反分析对抗（`MultidexPacker`）**：
  * 外层 `classes.dex`（`5,872,860` 字节）中缺失 `com.digpbzgcd.pelnoisux.*` 业务实现类，真实业务逻辑与界面流转代码存放于加密资产 `assets/yi8gGhj/GahijUfed1.88a`（2.24 MB）与 `GahijUfed2.88a`（420 KB，外层为 zlib，内层为无 `dex\n` 魔数的非常规加密 DEX）。
  * 装载器 `com.beans.kaspo.g#a` 对字符串实施 XOR 解密，并通过反射调用 `ActivityThread`（`currentActivityThread` / `getInstrumentation` / `newApplication` / `mAllApplications` / `mInitialApplication` / `mBoundApplication`）在运行期将进程 `Application` 替换为 `com.digpbzgcd.pelnoisux.App` 后动态装载加密 DEX；同时具备 `anti_vm`（`Build.*`、`ro.kernel.qemu`、模拟器文件、SIM 与运营商检查）与 `anti_debug`（`Debug.isDebuggerConnected`）环境检测。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本档案依据本地在野实样静态取证与真机 UTG 复现整理（原归档无外部公开网页报告 URL；关联主事件档案见 `[事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据.md`）。
* **真实下载样本**：
  * **样本实体（`Hydra` 仿 `BAWAG Security`）**：完整 SHA-256 `f49e1713594da76ab2beb1aee8d31edf634737273b711fd6519137b1a39f8016`
  * **样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hydra_f49e1713594da76a.apk`
  * **本地实验落盘路径**：[Hydra__f49e171359.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Hydra__f49e171359.apk)
  * **本地真机 UTG 复现目录**：[Hydra__f49e171359](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Hydra__f49e171359)
