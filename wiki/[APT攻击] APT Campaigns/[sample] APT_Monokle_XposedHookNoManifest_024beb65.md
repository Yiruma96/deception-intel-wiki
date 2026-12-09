# [sample] 俄罗斯 STC APT Monokle 木马化 Skype（微软 MSA 外壳、Manifest 零声明与 Xposed 伪造 Settings.Secure 实样）

* **攻击类型**：APT 移动间谍软件 · 盗用正版通讯应用与官方登录 SDK 外壳、Root 静默批量授权限及 Xposed 钩子伪造 `Settings.Secure` 启用无障碍键盘记录
* **活跃时间与地区**：2019 年 Lookout 公开披露并收录于 MalRadar 样本集 · 归因关联俄罗斯特种技术中心（STC）定向间谍活动 · 具体发案数、受害地区与感染量原始记录未披露
* **涉事软件与样本**：伪装宿主应用 `Skype`（盗用正版包名 `com.skype.raider`，携带 `com.skype.android.SkypeApplication` 与微软在线身份认证 SDK `com.microsoft.onlineid.*` 及 `assets/msa/signup.live.com` 页面，`2019`，APK 体积 `39,621,945` 字节，含 `3` 个未加壳 DEX 共 `17,586,032` 字节，内嵌 `15` 份 HTML/JS 资产） · 恶意内部命名空间 `secupd`、`com.system.security_update` 与 `com.smartagents.system_service` · 恶意家族 `Monokle` · 未在 Manifest 注册的无障碍服务类 `secupd.xposed.keylogger.AccessService`（内部日志 TAG 为 `RecorderService`，伪造全限定组件名 `com.smartagents.system_service/com.system.security_update.xposed.keylogger.AccessService`） · 导出后台服务 `secupd.BackgroundService`（action `com.smartagents.system_service.BackgroundService`） · Manifest 声明 `35` 项权限，高危权限含 `PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`、`PROCESS_OUTGOING_CALLS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 等（未声明 `BIND_ACCESSIBILITY_SERVICE`） · SHA-256：`024beb6513d8fc73839fa4f9e4a2790f1e71528256f2b88f89db1099b70b1096` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Monokle_024beb6513d8fc73.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借正版 Skype 包名与微软 MSA 登录 SDK 外壳掩护投递

* **行为序列与强迫交互**：
  1. 攻击者直接盗用正版 Skype 的包名 `com.skype.raider`、桌面名称 `Skype` 与 `com.skype.android.SkypeApplication` 入口，保留完整的微软在线身份认证 SDK（`com.microsoft.onlineid.*` 及 `assets/msa/signup.live.com` 等网页资产），使应用在安装与冷启动阶段呈现为正常的 Skype 聊天与通话客户端。
  2. 在常规交互路径中，应用仅在用户首次使用相机、麦克风或通讯录且权限被永久拒绝时，弹出正版 Skype 原生对话框 `com.skype.android.util.permission.PermissionDialog`，提供确认跳转系统应用信息页（`android.settings.APPLICATION_DETAILS_SETTINGS`）及取消按钮，完全不涉及任何无障碍授权引导或循环强跳。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段针对恶意目的的额外诱骗话术（界面仅运行正版 Skype 登录与常规权限说明流程）。

#### 阶段 2：导出后台服务触发 Root/Shell 静默批量提权

* **行为序列与强迫交互**：
  1. 独立于正版 Skype 界面流之外，恶意模块在 `AndroidManifest.xml` 中注册了导出后台服务 `secupd.BackgroundService`（`android:exported="true"`，action 为 `com.smartagents.system_service.BackgroundService`）。
  2. 服务在 `onCreate()` 中直接调用 `secupd.ServiceEngine.GrantAllPermissions()`；当设备存在 Root 或 NaNo 提权条件时，在无任何用户交互与 UI 提示的情况下批量执行 `pm grant` 与 `appops set` 命令，静默为自身授予短信、相机、通讯录、悬浮窗（`SYSTEM_ALERT_WINDOW`）及修改系统设置（`WRITE_SETTINGS`）等高危权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（权限授予全部通过底层静默命令行完成）。

#### 阶段 3：Manifest 零注册下利用 Xposed 钩子伪造 `Settings.Secure` 无障碍启用状态

* **行为序列与强迫交互**：
  1. 样本 `AndroidManifest.xml` 中既无 `android.accessibilityservice` 组件，也无 `BIND_ACCESSIBILITY_SERVICE` 权限、`res/xml` 无障碍配置文件或 `ACCESSIBILITY_SETTINGS` 跳转逻辑，系统无障碍服务列表完全不显示任何条目。
  2. 在部署了 Xposed 框架的设备上，恶意钩子 `secupd.xposed.keylogger.KeyLogger$10#afterHookedMethod` 与 `KeyLogger$11#afterHookedMethod` 拦截 `Settings.Secure.getStringForUser` 的调用结果：
     * 当读取键名 `enabled_accessibility_services` 时，强制将返回值篡改为伪装成系统安全更新的组件串 `com.smartagents.system_service/com.system.security_update.xposed.keylogger.AccessService`；
     * 当读取键名 `accessibility_enabled` 时，强制将返回值篡改为 `"1"`。
  3. 由此系统与第三方框架被欺骗认为该无障碍服务「已启用」，而受害者从未见过授权条目，也无法在常规系统设置界面中发现或撤销该授权。
* **真实诱骗原话 / 界面文案**：本阶段在系统设置数据层静默完成返回值伪造，未向用户展示界面文案。

#### 阶段 4：静默激活 `RecorderService` 捕获窗口文本与外发击键数据

* **行为序列与强迫交互**：
  1. 伪造状态生效后，未在 Manifest 注册的 `secupd.xposed.keylogger.AccessService`（代码内部日志 TAG 为 `RecorderService`）立即接收无障碍事件回调 `onAccessibilityEvent()`。
  2. 间谍服务持续抓取当前前台应用包名与界面控件输入文本，并通过自定义广播通道 `com.system.security_update.xposed.ontextchanged`（常量 `ONTEXTCHANGED_BROADCAST_FILTER`）向外传输窃取内容，同时 `KeyLogger` 钩子还会监听 `enabled_accessibility_services` 变更并写入日志。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **样本物理指纹与二进制取证（实样 `024beb65...apk`）**：
  * APK 全长 `39,621,945` 字节，含 `3` 个未加壳 DEX（总计 `17,586,032` 字节），`AndroidManifest.xml` 声明 `35` 项权限，内嵌 `15` 份 HTML/JS 资产（主要来自 `assets/msa/signup.live.com` 微软 MSA 外壳）。
  * 全包 `res/` 目录及 `AndroidManifest.xml` 检索 `ACCESSIBILITY_SETTINGS` 与 `accessibilityservice` 元数据均为零命中。
* **静默提权与 Xposed 数据层伪造关键代码锚点**：

```text
AndroidManifest.xml (lines 421-425):
  secupd.BackgroundService (android:exported="true", action="com.smartagents.system_service.BackgroundService")

Silent Privilege Escalation (secupd.ServiceEngine#GrantAllPermissions):
  pm grant <pkg> android.permission.SYSTEM_ALERT_WINDOW
  appops set <pkg> android:system_alert_window allow
  appops set <pkg> android:write_settings allow

Xposed Settings.Secure Forgery (secupd.xposed.keylogger.KeyLogger$10 / $11#afterHookedMethod):
  Hook target : Settings.Secure.getStringForUser
  Key "enabled_accessibility_services" -> setResult("com.smartagents.system_service/com.system.security_update.xposed.keylogger.AccessService")
  Key "accessibility_enabled"          -> setResult("1")

Hidden Keylogger Service (secupd.xposed.keylogger.AccessService, TAG="RecorderService"):
  onAccessibilityEvent -> capture foreground package & UI text
  Exfiltration broadcast: ONTEXTCHANGED_BROADCAST_FILTER = "com.system.security_update.xposed.ontextchanged"
```

* **静态对抗特征**：
  * **合法高可信外壳掩护**：完整保留正版 `Skype`（`com.skype.raider`）业务代码与微软 MSA 登录 SDK，且常规运行时权限拒绝仅做一次性 `APPLICATION_DETAILS_SETTINGS` 跳转，在无 Xposed 环境下几乎完全表现为正常应用。
  * **数据层替代 UI 层对抗**：通过 Xposed 钩子直接在 `Settings.Secure.getStringForUser` 返回值层面伪造无障碍启用状态，实现“系统列表彻底隐身 + 常规撤权路径失效”的强对抗效果。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Lookout Threat Report: Lookout Discovers Monokle (PDF)](https://www.lookout.com/documents/threat-reports/lookout-discovers-monokle-threat-report.pdf)
  * 关联父级事件档案：`wiki/[APT攻击] APT Campaigns/[APT] Monokle俄罗斯STC定向安卓间谍框架：Root静默写入与Xposed钩子免注册劫持无障碍.md`
* **真实下载样本**：
  * 所属数据集：`MalRadar_2014_2021` · 完整 SHA-256：`024beb6513d8fc73839fa4f9e4a2790f1e71528256f2b88f89db1099b70b1096`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Monokle_024beb6513d8fc73.apk`
  * 本地原始样本库路径：[Monokle__024beb6513.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Monokle__024beb6513.apk)
