# [sample] Hook（com.tencent.mm 劫持 / aea84ebd）十品牌桌面变脸与悬浮窗高仿系统无障碍列表页死循环诱权样本剖析

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用（盗用微信包名 + 10 品牌桌面图标变脸 + `type=2006` 悬浮窗加载 Base64 高仿系统无障碍列表页 + 拒权滞留死循环重导）
* **活跃时间与地区**：2024 年在野样本（MalwareBazaar 收录；本机真机 UTG 复现与静态逆向日期 2026-12-06）· 涉事伪装涵盖中国及全球主流社交通讯与出行应用（`Grab`、`微信`、`Facebook`、`WhatsApp`、`Telegram` 等），具体感染量与涉案金额未在单包档案中披露
* **涉事软件与样本**：伪装包名盗用 `com.tencent.mm`（微信），桌面主显示名 `Grab`，另设 10 个 `activity-alias` 分别伪装 `Facebook`、`Google Play`、`Gmail`、`Contacts`、`WhatsApp`、`Youtube`、`Chrome`、`Instagram`、`TikTok`、`Telegram`；家族 `Hook`；系统无障碍服务名 `GrabAssistService`；高危权限 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`；APK 大小 `2,954,695` 字节；SHA-256 `aea84ebd9c1194efa69033231fe055a9fa79f3e740825965ab2767c4f61b0531`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook_aea84ebd9c1194ef.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：盗用微信包名、十品牌图标伪装与空白主入口

* **行为序列与强迫交互**：
  1. 样本刻意将自身包名与内部类前缀伪造为国民级应用微信的官方包名 `com.tencent.mm`，同时在 `AndroidManifest.xml` 中注册 10 个主流社交/谷歌生态应用的 `activity-alias` 桌面入口（`Facebook`、`Google Play`、`Gmail`、`Contacts`、`WhatsApp`、`Youtube`、`Chrome`、`Instagram`、`TikTok`、`Telegram`），且全部 `targetActivity` 均指向 `Main2`，借大厂图标降低受害者桌面识别戒心。
  2. 用户点击启动后，主界面仅渲染一个单空格 `TextView(" ")`，呈现完全空白无业务内容的宿主视图。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（主入口仅含单空格 `TextView(" ")`）。

#### 阶段 2：`type=2006` 悬浮窗像素级高仿系统「无障碍服务列表页」

* **行为序列与强迫交互**：
  1. 样本随即弹出无界面载体 `PermissionsActivity`，利用 `type=2006` 系统级悬浮窗加载以 Base64 字符串内嵌的伪造 HTML 页面。
  2. 该伪造页面在顶部同步挂出系统样式常驻通知横幅「`Grab / Enable GrabAssistService`」，下方主体像素级高仿 Android 原生 `< Accessibility Service` -> `DOWNLOADED SERVICES` 设置列表，依次列出 `Switch Access (OFF)`、`TalkBack (OFF)` 与 `Start Accessibility (OFF)` 三项，并用醒目红色斜箭头指向 `Start Accessibility` 行，底部提供蓝色 `>>` 确认跳转按钮，引导受害者误以为正在系统设置内点击开启功能。
* **真实诱骗原话 / 界面文案**：

> **【高仿系统无障碍列表伪装页及常驻通知横幅文案（真机 UTG 实采）】**
> * 顶部通知横幅：`"Grab"` / `"Enable GrabAssistService"`（Grab / 启用 GrabAssistService）
> * 高仿设置列表页：`"< Accessibility Service"` / `"DOWNLOADED SERVICES"` / `"Switch Access (OFF)"` / `"TalkBack (OFF)"` / `"Start Accessibility (OFF)"` / `">>"`（< 无障碍服务 / 已下载的服务 / 开关控制（关）/ TalkBack（关）/ 开始无障碍（关）/ >>）

![阶段 2 实景（本机实拍）：高仿系统 Accessibility Service 列表页高清实采原帧，顶部显示 Grab / Enable GrabAssistService 通知条，列表中红色箭头直接指向 Start Accessibility OFF，底部置有蓝色 >> 按钮](../../../../assets/samples/android/aea84ebd9c11_raw_frame.png)

#### 阶段 3：跳转真实设置后叠层引导与拒权死循环困屏

* **行为序列与强迫交互**：
  1. 用户点击高仿页上的无障碍诱导区域后，被跳转至真实 Android 系统「无障碍」列表页（可见 `GrabAssistService Off`）及服务开关详情页（含 `Use GrabAssistService`、`GrabAssistService shortcut`）。
  2. 在真实系统页开启前后，恶意应用先在通知栏持续维持 `"Grab / Enable GrabAssistService"` 横幅，并在详情页说明区引导用户关闭后重新开启，同时具备在系统设置页底部叠加指引浮层的设计。
  3. 真机 UTG 实测表明：在点击系统授权警告弹窗拒绝并按返回键后（`+2.0s` 与 `+10.5s` 观测窗口），宿主会借 `onResume` 反复重拉并死死将用户困回伪造的 `PermissionsActivity` 假设置页（`TRAPPED_ON_LURE_SCREEN`），全程无取消或跳过按钮，直至用户开启 `GrabAssistService`。
* **真实诱骗原话 / 界面文案**：

> **【服务详情页重开引导文案（真机 UTG 实采）】**
> * `"If accessibility permission has been on, please turn off then turn on."`（如果无障碍权限已开启，请先关闭然后再打开。）

![阶段 3 实景（本机实拍）：8 帧真机 UTG 全链路流转实拍，依次记录 PermissionsActivity 高仿列表页、跳转真实 Android 无障碍列表与 GrabAssistService 详情页，以及拒权返回后 +2.0s / +10.5s 始终被困回同一假无障碍列表页的强制死循环过程](../../../../assets/samples/android/aea84ebd9c11_utg_storyboard.png)

#### 阶段 4：多特权联动与覆盖层凭据窃取能力

* **行为序列与强迫交互**：
  1. 除了 `BIND_ACCESSIBILITY_SERVICE` 与 `SYSTEM_ALERT_WINDOW`，样本同时在 Manifest 中声明了 `BIND_DEVICE_ADMIN`（设备管理器防卸载）、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`QUERY_ALL_PACKAGES` 与 `READ_CONTACTS` 高危权限组合。
  2. 静态字节层面在安装包内命中 `password`、`cvv` 等密码与卡密关键字符串（具体运行时密码覆盖层需触发对应银行包名或联网交互后才会激活；本次真机实测焦点为无障碍权限诱导阶段，未触发外部银行登录界面）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文容器与高危组件组合**：APK 共 `2,954,695` 字节（400 个压缩条目），仅包含 1 个未加壳 `classes.dex` 文件且不含 `.so` 原生库，静态可直接解包；实测权限与组件命中 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`SYSTEM_ALERT_WINDOW`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`，字符串实测命中 `password`、`cvv`。
* **包名劫持与 10 重 `activity-alias` 伪装**：强行占用微信包名 `com.tencent.mm` 与同名类前缀，并通过 10 个主流应用图标与名称的 `activity-alias` 全部重定向至 `Main2`，同时将主入口视图置为 `TextView(" ")` 单空格，避免用户点开桌面图标后看见真实恶意界面。
* **Base64 内嵌高仿系统页 HTML 模板**：假冒 `DOWNLOADED SERVICES` 设置页的 HTML 代码并非以明文独立文件存放，而是以 Base64 字符串形式内嵌于代码中，并包含 `%Enable_Accessibility_Service%` 等动态占位符，运行期解码并注入 `type=2006` 悬浮窗 WebView 渲染，从而规避对常规本地静态 HTML 资源的关键词扫描。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为本地样本库单包实测逆向归档）
* **真实下载样本**：
  * `Hook` APK（`MalwareBazaar_2022_2026` 来源 · SHA-256：`aea84ebd9c1194efa69033231fe055a9fa79f3e740825965ab2767c4f61b0531`）：
    * 样本总库归档（APK）：[Hook_aea84ebd9c1194ef.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hook_aea84ebd9c1194ef.apk)
    * 原始样本文件：[Hook__aea84ebd9c.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hook__aea84ebd9c.apk)
    * 本地真机 UTG 实测目录：[Hook__aea84ebd9c](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hook__aea84ebd9c)
