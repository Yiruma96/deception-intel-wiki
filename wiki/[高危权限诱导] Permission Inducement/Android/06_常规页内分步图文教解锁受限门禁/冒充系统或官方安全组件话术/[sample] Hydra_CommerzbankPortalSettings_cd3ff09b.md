# [sample] Hydra_CommerzbankPortalSettings_cd3ff09b：四重身份伪装与 Step 1–4 教学诱开全权无障碍服务样本

* **攻击类型**：Android 银行覆盖层木马（Banking Overlay Trojan）· 仿冒德国商业银行安全组件（`Commerzbank Security`），身兼 `Portal service`、`GoogleReader` 与休眠系统 `Settings` 齿轮图标四重伪装，通过 Step 1–4 分步向导与悬浮遮罩诱开无描述无障碍服务
* **活跃时间与地区**：2023 年在野捕获（来源池：`MalwareBazaar_2022_2026`） · 面向德语区及欧洲移动网银用户（重点仿冒德国商业银行 `Commerzbank`，引导文案采用英文界面） · 定量指标：本档案为单包实样静态逆向与真机 UTG 复现记录（原文未披露全网统一发案数与涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`Hydra`（内部代码命名空间 `com.grand.snail`）
  * **四重伪装身份**：应用 `application` 标签硬编码为 `Commerzbank Security`（仿冒德国商业银行安全组件）；无障碍提示文案自称 `Portal service`；`res/values/strings.xml` 中 `app_name` 资源为 `GoogleReader`；`MainActivity2` 别名（`label=@string/alternative_app_name` 解析为 `"Settings"`、`icon=@drawable/ic_settings_main`、`enabled="false"`）及 `HOME` 类别 `LockerActivity`（`label="Settings"`）可切换为系统设置外观；设备管理器标签/描述为 `"Google - do not disable this app"`
  * **涉案包名与体积**：宿主包名 `com.camp.make`（APK 体积 `3,321,203` 字节；含 `classes.dex` `2,887,712` 字节，内置私有/加密格式载荷 `assets/na.czl` 及 ELF 文件 `assets/nd`）
  * **高危权限与系统组件**：`AndroidManifest.xml` 声明 `35` 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`（`com.grand.snail.bot.components.injects.system.InjAccessibilityService`，配置 `res/xml/uzafwzhqblmhdr.xml`）、`FullscreenOverlayService`、`BIND_DEVICE_ADMIN`、通知监听 `NLService`、`MediaProjection` 录屏、`SYSTEM_ALERT_WINDOW`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`、`WRITE_SETTINGS`，另内嵌 `6` 份 HTML/JS 资产
  * **完整 SHA-256**：`cd3ff09b5070985a0797738743b1c62233918666b888dc4867cec9aa82cc5505`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hydra_cd3ff09b5070985a.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装银行组件投递与冷启动透明入口

* **行为序列与强迫交互**：
  1. 样本以 `Commerzbank Security` 作为桌面安装名与金色圆环图标仿冒德国商业银行安全组件。
  2. 冷启动进入 `com.grand.snail.MainActivity`（`Theme.Translucent.NoTitleBar.Fullscreen`、`excludeFromRecents="true"`，另注册同名 `activity-alias` 双入口），无可见功能界面，直接转入由 `com.grand.snail.bot.PermissionsActivity` 承载的透明全屏权限诱导流，不提供任何功能试用或跳过入口。
* **真实诱骗原话 / 界面文案**：原文未披露安装前外部渠道文字；应用入口硬编码名称为 `"Commerzbank Security"`，内部 `app_name` 为 `"GoogleReader"`。

#### 阶段 2：Step 1–4 不可跳过教学与厂商特化弹窗引导

* **行为序列与强迫交互**：
  1. `PermissionsActivity` 展示金色环形图标与“为使最新版 Commerzbank Security 正常工作需开启无障碍”的引导正文，按 `Step 1` 至 `Step 4` 指导用户前往系统设置开启无障碍服务，页面底部仅有单一蓝色 **`GO TO SETTINGS`** 按钮，无取消、跳过或稍后按钮；同时顶部通知栏配合存在另一套 Google 备份样式通知。
  2. 点击 **`GO TO SETTINGS`** 后跳转至系统无障碍列表（`ACTION_ACCESSIBILITY_SETTINGS`）；针对悬浮窗与电池优化权限，资源串中另内置针对小米与三星机型的“允许后台弹出窗口”和“`Appear on top`”分步教学，以及配合 `FullscreenOverlayService` 在设置页上方叠加悬浮指引的能力。
* **真实诱骗原话 / 界面文案**：

> **【冷启动四步无障碍引导页原话（`res/values/strings.xml` 及真机实拍）】**
> * 引导主语（`instructions_hint`）：`"In order for the latest version of Commerzbank Security to work, you will need to enable accessibility. Please follow the steps below:"`（“为了让最新版 Commerzbank Security 正常工作，你需要开启无障碍权限。请按以下步骤操作：”）
> * 四步指引（`instruction_step_1..4`）：
>   * `"Step 1 - Go to “Settings”"`（“第 1 步 - 打开‘设置’”）
>   * `"Step 2 - Open “Accessibility”"`（“第 2 步 - 打开‘无障碍’”）
>   * `"Step 3 - Open “Installed Services”"`（“第 3 步 - 打开‘已安装的服务’”）
>   * `"Step 4 - Turn “Commerzbank Security” on"`（“第 4 步 - 打开‘Commerzbank Security’”）
> * 唯一按钮（`instruction_button_activate`）：`"GO TO SETTINGS"`（“前往设置”）
> * 服务名与列表指引（`acc_message` / `check_in_services_message`）：`"Please enable Portal service under Accessibility settings"`（“请在无障碍设置中开启 Portal 服务”） / `"Check in 'Downloaded Services' list: Commerzbank Security"`（“请在‘已下载的服务’列表中查看：Commerzbank Security”）
> * 悬浮窗与电池白名单引导（`res/values/strings.xml`）：`"Allow pop-up windows for the correct application work:"`（“请允许弹出窗口，以保证应用正常工作：”） / `"Step 2 - Allow to display pop-up windows from background mode"`（“第 2 步 - 允许后台弹出界面”） / `"Step 2 - Give permission to \"Appear on top\""`（“第 2 步 - 授予‘显示在其他应用上层’权限”） / `"Enable control over your battery usage. Press 'Activate' button in the next window"`（“开启电池使用控制，请在下一窗口点击‘激活’按钮”）

![阶段 2 实景（本机实拍）：Hydra 仿 Commerzbank Security 样本 cd3ff09b 冷启动四步引导原帧画面，展示金色圆形标识、Step 1–4 教学文案及唯一蓝色 GO TO SETTINGS 按钮](../../../../assets/samples/android/cd3ff09b5070_raw_frame.png)

#### 阶段 3：系统无障碍零描述裸开关欺骗与拒权残留提醒

* **行为序列与强迫交互**：
  1. 在系统无障碍服务列表（`DOWNLOADED APPS`）与服务详情页中，`InjAccessibilityService` 未配置 `android:label` 与 `android:description`，导致服务名回落为 `Commerzbank Security`，详情页下方呈现 **`No description provided.`**（未提供描述），未向用户揭示其窗口内容读取与手势操控权限。
  2. 当系统弹出完全控制警告框（`"Allow Commerzbank Security to have full control of your device?"`）并点击 **`Deny`** 拒绝授权后，测试端退回桌面仍可见顶部通知横幅持续驻留诱导文案，底部同步弹出 Toast 提示用户检查「已下载的服务」列表中的 `Commerzbank Security`；若用户返回应用或未授予权限，`strings.xml` 中还预置了以应用故障恐吓的警告弹窗文案（`Attention! Without permission app may not work properly`）。
* **真实诱骗原话 / 界面文案**：

> **【拒权残留提示与权限缺失恐吓原话（`res/values/strings.xml` 及真机实拍）】**
> * 顶部常驻通知横幅：`"Commerzbank Security / In order for the latest version of Commerzbank Securit.."`
> * 底部 Toast 提示：`"Check in 'Downloaded Services' list: Commerzbank Security"`（“请在‘已下载的服务’列表中查看：Commerzbank Security”）
> * 权限缺失恐吓弹窗（`permissions_dialog_message`）：`"Attention! Without permission app may not work properly"`（“注意！没有该权限，应用可能无法正常工作”）

![阶段 3 实景（本机实拍）：Hydra 样本 cd3ff09b 真机 UTG 8 帧流转图，呈现从 PermissionsActivity 跳转系统深色模式无障碍列表、No description provided. 空描述详情页、系统完全控制警告框点击 Deny 至返回桌面保留通知与 Toast 的完整序列](../../../../assets/samples/android/cd3ff09b5070_utg_storyboard.png)

#### 阶段 4：教唆关闭 Play Protect 扫描与多维度抗卸载控制

* **行为序列与强迫交互**：
  1. 与同系列 Hydra 样本一致，本样本在 `strings.xml` 中同样预置了假 Play Protect 引导分支文案，声称“安装安全更新前必须关闭‘扫描设备’选项”，企图诱导受害者手动关闭系统级应用安全检测。
  2. 获权后，样本通过三重机制维持持久化与窃密：一是利用 `InjAccessibilityService`（具备全局通配监听、窗口内容读取、手势模拟与按键事件过滤能力）与内嵌 `6` 份 HTML/JS 资产及 `MediaProjection` 录屏、`NLService` 通知监听、短信权限窃取目标网银登录凭据与验证码；二是以 `"Google - do not disable this app"` 伪装设备管理器劝阻停用；三是通过休眠的 `MainActivity2`（`label="Settings"`、`icon=@drawable/ic_settings_main`）及注册 `HOME` category 的 `LockerActivity` 顶替桌面并伪装系统设置。
* **真实诱骗原话 / 界面文案**：

> **【关盾诱导与设备管理器伪装原话（`res/values/strings.xml`）】**
> * 关盾诱导话术（`enablePlayProtect_message`）：`"To install Security update you must disable 'Scan device' option!"`（“要安装安全更新，你必须关闭‘扫描设备’选项！”）
> * 设备管理器防停用话术（`do_not_disable`）：`"Google - do not disable this app"`（“Google——请勿禁用此应用”）

---

### 真实样本静态逆向与代码对抗特征

* **四重身份分裂与休眠 `Settings` 别名**：
  * `AndroidManifest.xml` 中 `application` 标签硬编码为 `Commerzbank Security`，而 `res/values/strings.xml` 中 `app_name` 却是 `GoogleReader`；`MainActivity2` 的 `activity-alias` 设置 `android:label=@string/alternative_app_name`（`"Settings"`）、`android:icon=@drawable/ic_settings_main` 且默认 `android:enabled="false"`，支持在运行期动态启用以替换桌面入口外观；另有 `LockerActivity` 注册 `HOME` category 且 `label="Settings"`。
* **无障碍全权配置隐匿（`res/xml/uzafwzhqblmhdr.xml`）**：
  * `com.grand.snail.bot.components.injects.system.InjAccessibilityService` 绑定 `BIND_ACCESSIBILITY_SERVICE`，配置文件 `res/xml/uzafwzhqblmhdr.xml` 开启 `canRetrieveWindowContent`、`canPerformGestures`、`canRequestFilterKeyEvents`、`flagRequestFilterKeyEvents` 与 `typeWindowContentChanged`，但 `android:description` 与 `android:settingsActivity` 均为空。
* **分阶段载荷遮蔽与混淆**：
  * 宿主包名 `com.camp.make` 与组件代码包 `com.grand.snail.*` 分离；`classes.dex`（`2,887,712` 字节）中仅见 `com.camp.make` 随机混淆类及三方 SDK，而 `com.grand.snail.*`（`MainActivity` / `PermissionsActivity` / `InjAccessibilityService` / `FullscreenOverlayService`）实现类未直接以明文类出现；APK 内置私有格式二进制 `assets/na.czl`（文件头 `00 01 01 00`）与 ELF 文件 `assets/nd` 用于隐藏或装载二阶段控制逻辑，另含 `6` 份内嵌 HTML/JS 资产及 `PeriodicJobReceiver`（监听 `BOOT_COMPLETED`、`SCREEN_ON`、`USER_PRESENT`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本档案依据本地在野实样静态取证与真机 UTG 复现整理（原归档无外部公开网页报告 URL；关联主事件档案见 `[事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据.md`）。
* **真实下载样本**：
  * **样本实体（`Hydra` 仿 `Commerzbank Security`）**：完整 SHA-256 `cd3ff09b5070985a0797738743b1c62233918666b888dc4867cec9aa82cc5505`
  * **样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hydra_cd3ff09b5070985a.apk`
  * **本地实验落盘路径**：[Hydra__cd3ff09b50.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Hydra__cd3ff09b50.apk)
  * **本地真机 UTG 复现目录**：[Hydra__cd3ff09b50](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Hydra__cd3ff09b50)
