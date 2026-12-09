# [sample] Android 2026 俄语同形字木马 Oбнoвлeниe Мinеcraft... 伪造辅助工具属性与「隐藏请求」拆盾教唆实样分析（9e57476a）

* **攻击类型**：高危权限诱导 · 西里尔/拉丁同形字更新伪装 + 伪造 `isAccessibilityTool` 绕过 Android 13+ 受限设置 + 手机开关插画诱导 + 教唆关闭悬浮窗与录屏对抗系统拦截
* **活跃时间与地区**：2026 年在野捕获（收录于 MalwareBazaar 2022–2026 样本池） · 主要针对俄语及多语种 Android 13（`targetSdkVersion=33`）终端用户
* **涉事软件与样本**：
  * **恶意家族**：未归属家族（暂标记为 `MinecraftUpdate-A11y-2026` / `Unattributed`）
  * **伪装应用名称与包名**：`Oбнoвлeниe Мinеcraft...`（使用西里尔同形字母 `О/б/н/е/и/с` 混排拉丁字母 `М/i/craft` 并在末尾加省略号制造截断感；包名 `com.vuji.luzudomi`，`targetSdkVersion=33`）
  * **系统组件冒充字符串**：`Google Services Framework`（`system_service_label`）、`System Core`、`Network Interface`
  * **签名证书**：`Common Name: Hurifiso Juqehabe, Organizational Unit: Nexus Inc, Organization: Global Solutions, Locality: Berlin, State/Province: NY, Country: ES`（地理信息自相矛盾的伪造证书）
  * **核心组件与加密载荷**：诱饵外壳类 `TalavovuFactory58e8`；启动入口 `com.vuji.luzudomi.activities.GoniyulujufoActivity_a12f`；无障碍服务 `com.vuji.luzudomi.services.DagadizexoService_a186`（运行进程 `:vnc_Svc_68e27311`，`settingsActivity=".activities.GatewayActivity"`）；设备管理员接收器 `ViwexixubuReceiver_5a4e`；高熵加密载荷 `assets/bglwnb/{iypitkpj.db,mmsvczyt.db,pmnprcvk.bin}` 及原生加载/传输库 `libldpnddb.so`、`libreality_transport.so`
  * **高危权限与能力**：静态清单特征台账记录 49 项权限（确定性 Manifest 核验声明 35 项核心权限，`a11y=1`、`admin=1`、`vpn=0`），命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_INSTALL_PACKAGES`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`；无障碍配置伪造 `android:isAccessibilityTool="true"` 并启用 `typeAllMask`、`canRetrieveWindowContent=True`、`canPerformGestures=True`、`canTakeScreenshot=True`、`flagRequestFilterKeyEvents`、`flagRetrieveInteractiveWindows`
  * **本地实样 SHA-256 与路径**：`9e57476abdac74d094d55d9868308f2ab88090be12e0f0460ec129d53ccf244a`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/MinecraftUpdate-A11y-2026_9e57476abdac74d0.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：同形字更新伪装与无桌面图标隐蔽启动

* **行为序列与强迫交互**：
  1. 样本以 `"Oбнoвлeниe Мinеcraft..."`（俄语「更新」与同形字混排的 Minecraft 伪装名）诱骗受害者下载安装，同时在资源中储备 `"Google Services Framework"`、`"System Core"`、`"Network Interface"` 与 `"Installing system update…"` 等系统组件假身份。
  2. 为规避桌面图标暴露及常规启动检测，入口组件 `GoniyulujufoActivity_a12f` 在 Manifest 中仅声明 `LEANBACK_LAUNCHER`（无普通 `LAUNCHER` 桌面图标），并设置 `excludeFromRecents="true"` 与 `noHistory="true"`；另配置大量 `Theme.NoDisplay` 且 `label` 为随机十六进制（`933fa`、`44cba`、`83a8a`）的隐藏 Activity 作为静默跳转跳板。
  3. 实际动态运行拉起 `QewohequyuAuthbc6d` 等组件后仅渲染白底 `"Loading..."` 转圈加载页，等待底层由 `libldpnddb.so` 从 `assets/bglwnb/` 读取并解密核心业务载荷接管流程。
* **真实诱骗原话 / 界面文案**：

> **【同形字应用名与假系统更新预警文案（`res/values/strings.xml`）】**
> * `"Oбнoвлeниe Мinеcraft..."`（西里尔与拉丁字符混排：Minecraft 更新…）
> * `"Installing system update…"`（「正在安装系统更新…」）
> * `"Do not restart or use your device during the update to avoid data loss and system errors."`（「更新期间请勿重启或使用设备，以免数据丢失与系统错误。」）

![阶段 1 实景（本机实拍）：`MinecraftUpdate-A11y-2026`（`9e57476abdac`）动态运行流转：桌面不留常规启动入口，静默跳转 `QewohequyuAuthbc6d` 后持续停留在白底「Loading...」加载页面](../../../../assets/samples/android/9e57476abdac_utg_storyboard.png)

#### 阶段 2：页内高仿手机开关插画与隐私防泄露话术引导

* **行为序列与强迫交互**：
  1. 加密载荷随后拉起 `res/layout/activity_coral_cobra.xml` 引导页，顶部配置锁图标与 `"INSTALLING SECURE APP"` 标识，正题以 `"ACTIVATION OF PROTECTION"` 及「防止个人数据泄露」的隐私保护承诺说服用户开启无障碍权限。
  2. 页面中央内嵌**高仿手机模拟插画**（`phone_mock_frame` 画框 + 伪状态栏 `12:00` + 伪列表标题 `"Accessibility"` + 动态填入伪装应用名的 `tvMockAppName` + 假开关图标 `mock_toggle_off`），将系统设置页的开启操作视觉化为页内示意图以降低用户警觉。
  3. 插画下方配合三步文字教学及底部单一 `"OPEN SETTINGS"` 按钮（布局中未设取消或跳过按钮，仅依赖物理返回键或系统交互退回）。
* **真实诱骗原话 / 界面文案**：

> **【引导页主视觉与隐私承诺话术（`activity_coral_cobra.xml` / `strings.xml`）】**
> * `"INSTALLING SECURE APP"`（「正在安装安全应用」）
> * `"ACTIVATION OF PROTECTION"`（「启用保护」）
> * `"To protect your personal data from leaks, the app needs to activate the \"Accessibility\" feature. Follow the instructions below to open settings."`（「为防止您的个人数据泄露，本应用需要开启“无障碍”功能。请按下方说明打开设置。」）
>
> **【页内手机模拟插画与三步操作指引（`cc_mock_title` / `cc_step_1–3` / `cc_button`）】**
> * `"12:00"` / `"Accessibility"` / `"Oбнoвлeниe Мinеcraft..."`
> * `"1. Tap 'OPEN SETTINGS' below."`（「1. 点击下方“打开设置”。」）
> * `"2. On the opened screen, find %1$s."`（「2. 在打开的页面中找到 %1$s。」——`%1$s` 动态填入伪装应用名）
> * `"3. Enable the switch next to it."`（「3. 打开它右侧的开关。」）
> * `"OPEN SETTINGS"`（「打开设置」）

#### 阶段 3：伪造 `isAccessibilityTool` 跳转授权与「隐藏请求」拆盾教唆

* **行为序列与强迫交互**：
  1. 用户点击 `"OPEN SETTINGS"` 后跳转系统 `ACTION_ACCESSIBILITY_SETTINGS` 列表页。由于 `res/xml/acc_service.xml` 将服务的 `android:label` 与 `android:description` 全部复用为 `@string/app_name`（`"Oбнoвлeниe Мinеcraft..."`），系统无障碍列表中完全不显示「无障碍/辅助功能」相关用途说明。
  2. 同时样本在 `acc_service.xml` 中伪造声明 `android:isAccessibilityTool="true"`，企图借此声明绕过 Android 13+（`SDK 33`）针对非无障碍辅助工具的「受限设置（Restricted Settings）」安全封锁。
  3. 跳转后引导页进入 `Waiting for accessibility…` 轮询等待态持续施压；若系统因检测到屏幕覆盖或录屏激活（防 Tapjacking 机制）弹出「隐藏请求（hidden request）」安全拦截并禁止点击无障碍开关时，页面专门展示 `cc_hidden_request_hint` 补救提示，**直接教唆用户手动关闭悬浮窗、侧边栏并停止录屏**，人为解除系统的防劫持保护后再次授权。
* **真实诱骗原话 / 界面文案**：

> **【等待态催促与反系统拦截拆盾原话（`cc_waiting_accessibility` / `cc_hidden_request_hint`）】**
> * `"Waiting for accessibility…"`（「正在等待无障碍…」）
> * `"If you see an error about a hidden request — close floating windows, side panels, and stop screen recording, then try again."`（「如果你看到关于“隐藏请求”的错误——请关闭悬浮窗、侧栏并停止屏幕录制，然后重试。」）

![阶段 3 实景（同序列系统机制参照）：跳转 Android 系统 Accessibility 服务列表点击目标条目并弹出「Allow ... to have full control of your device?」系统无障碍授权确认框流转参照](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 4：设备管理员、悬浮窗与默认短信连环索权及全屏假更新掩护

* **行为序列与强迫交互**：
  1. 无障碍服务 `DagadizexoService_a186` 在独立进程 `:vnc_Svc_68e27311` 启用后，依托其已声明的 `typeAllMask`、`canRetrieveWindowContent`、`canPerformGestures`、`canTakeScreenshot` 与按键过滤权限，继续按权限阶梯推进：
     * **激活设备管理员（`ViwexixubuReceiver_5a4e`）**：弹出以 `"SYSTEM PROTECTION"` 为题的对话页，使用 `"Without this permission, the app cannot work"` 故障恐吓话术与「防恶意软件 / 系统数据加密 / 文件完整性控制」三项虚假理由强迫开启防卸载权限；
     * **授予悬浮窗权限**：展示 `"Grant 'Display Over Other Apps' Access"` 引导页；
     * **接管默认短信应用**：提示设为默认短信应用（仅该步骤提供 `"Having trouble? Skip"` 柔性退路）。
  2. 样本另内置全屏伪造「系统更新进度」覆盖层（`ov_*` 文案从解包、校验到应用补丁逐步推进）以及隐藏 WebView 载体（`activity_hidden.xml` / `activity_web_view.xml`），配合 `:core_Svc` / `:vnc_Svc` 多进程及 `KEEP_ALIVE` 音频保活机制，为远程 VNC 控屏、凭据窃密与动态载荷执行提供掩护。
* **真实诱骗原话 / 界面文案**：

> **【设备管理员恐吓诱导原话（`cc_admin_*`）】**
> * `"SYSTEM PROTECTION"` / `"ACTIVATE PROTECTION"`（「系统保护」/「启用保护」）
> * `"To protect diagnostic data and prevent unauthorized access, administrator rights are required."`（「为保护诊断数据并防止未授权访问，需要管理员权限。」）
> * `"Without this permission, the app cannot work"`（「没有此权限，应用无法运行」）
> * `"Protection from malware"` / `"Encryption of system data"` / `"File integrity control"`（「防恶意软件」/「系统数据加密」/「文件完整性控制」）
>
> **【悬浮窗与默认短信角色诱导原话（`pixel_guide_*` / `set_default_sms_app*`）】**
> * `"Grant 'Display Over Other Apps' Access"`（「授予“在其他应用上层显示”权限」）
> * `"2. Set as Default SMS App"` / `"Select our app in the 'SMS app' section"`（「2. 设为默认短信应用」/「在“短信应用”一栏中选择我们的应用」）
> * `"Having trouble? Skip"`（「遇到问题？跳过」）
>
> **【全屏系统更新进度覆盖层原话（`ov_phase1_sub1–3` / `ov_phase2_sub` / `ov_phase3_sub` / `ov_complete`）】**
> * `"Unpacking system update…"` / `"Verifying packages…"` / `"Preparing installation…"` / `"Applying system patches…"` / `"Cleaning up temporary files…"` / `"Update installed!"`（「正在解包系统更新…」/「正在校验安装包…」/「正在准备安装…」/「正在应用系统补丁…」/「正在清理临时文件…」/「更新已安装！」）

---

### 真实样本静态逆向与代码对抗特征

* **DEX 诱饵外壳与加密资产 / Rust 原生传输通道分离**：
  * **Decoy DEX 结构**：标准 `classes.dex` 仅 `11,344` 字节（5 个类，无商用加壳特征），`com.vuji.luzudomi.TalavovuFactory58e8#instantiateProvider` 在组件缺失时直接记录 `"Provider missing in decoy mode: "` 并返回 `NoOpProvider`；Manifest 声明的核心无障碍服务 `DagadizexoService_a186`、启动页 `GoniyulujufoActivity_a12f` 与 `GatewayActivity` 均不存在于该诱饵 DEX 中。
  * **原生加解密与加密通道**：真实载荷存储于高熵非标准格式的加密资产 `assets/bglwnb/{iypitkpj.db,mmsvczyt.db,pmnprcvk.bin}`，由 `lib/arm64-v8a/libldpnddb.so` 按明文路径读取加载；`libreality_transport.so` 内置 Rust `ring 0.17.14` 与 `curve25519-dalek`（AEAD / HKDF / ECDH）负责控制通道加密传输。DEX 中同时命中 `dynamic_dex_loader` 加载原语。
* **多维度清单与视觉伪装手法**：
  * **跨脚本同形字混淆**：`@string/app_name`（`Oбнoвлeниe Мinеcraft...`）混排西里尔字母与拉丁字母并截断收尾，同时作为桌面名、无障碍服务 `android:label` 与 `android:description`。
  * **伪造无障碍工具属性与高危全集声明**：`res/xml/acc_service.xml` 设置 `android:isAccessibilityTool="true"`、`android:settingsActivity=".activities.GatewayActivity"`、`typeAllMask`、`canRetrieveWindowContent="true"`、`canPerformGestures="true"`、`canTakeScreenshot="true"`、`flagRequestFilterKeyEvents` 与 `flagRetrieveInteractiveWindows`。
  * **多进程与隐藏跳转跳板**：服务与 Provider 采用随机后缀（如 `_a186`、`_aaf2`、`:vnc_Svc_68e27311`、`:core_Svc`）拆分进程，并保留无图标 `LEANBACK_LAUNCHER` 与随机十六进制标题的 `Theme.NoDisplay` 跳板 Activity，以及纯 WebView 隐藏载体 `activity_hidden.xml` 与 `activity_web_view.xml`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本实样来源于 MalwareBazaar 2022–2026 在野样本库采集与本地静态/动态取证归档，未附带额外第三方网页博客链接。
* **真实下载样本**：
  * [MalwareBazaar: 9e57476abdac74d0](https://bazaar.abuse.ch/sample/9e57476abdac74d094d55d9868308f2ab88090be12e0f0460ec129d53ccf244a/) | SHA-256: `9e57476abdac74d094d55d9868308f2ab88090be12e0f0460ec129d53ccf244a` | 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/MinecraftUpdate-A11y-2026_9e57476abdac74d0.apk`
