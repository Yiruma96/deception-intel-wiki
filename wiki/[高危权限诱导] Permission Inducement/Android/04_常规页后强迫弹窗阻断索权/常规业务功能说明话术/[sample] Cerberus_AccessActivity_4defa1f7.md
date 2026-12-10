# [sample] Cerberus 2023（com.framull.test / 4defa1f7）全屏阻断弹窗吞噬物理按键与多语种模板诱导开启无障碍案

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用与设备管理器反卸载木马
* **活跃时间与地区**：2023 年（本地在野 Android 恶意样本库实采） · 面向英语及简体中文等多语种受众（内置英/中/德多语种引导模板） · 实测真机 UTG 复现 5 节点 / 6 边，拒权后呈静默降级驻留
* **涉事软件与样本**：伪装桌面名称 `test`｜包名 `com.framull.test`｜恶意家族 `Cerberus`｜无障碍服务类名 `com.example.mmm.Services.Access`｜关键唤醒与界面类 `com.example.mmm.Services.srvWhileWorker`、`AccessActivity`｜高危权限（共 24 项 Manifest 权限，含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`CALL_PHONE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`）｜SHA-256 `4defa1f795d69d38168bffecbc19f571c61a095862713fd91cb646f344ef53c0`（样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_4defa1f795d69d38.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：后台高频轮询拉起与隐藏入口触发

* **行为序列与强迫交互**：
  1. 样本以桌面显示名 `test`（包名 `com.framull.test`）安装并驻留于设备后，后台服务 `com.example.mmm.Services.srvWhileWorker.onHandleIntent` 以 1 秒为周期持续轮询当前无障碍服务开启状态。
  2. 一旦检测到目标无障碍服务尚未启用并达到触发阈值，后台服务立即强制拉起空布局中转界面 `AccessActivity`，打断用户当前操作并进入强迫授权弹窗流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：全屏单按钮阻断弹窗与物理按键吞噬

* **行为序列与强迫交互**：
  1. `AccessActivity` 通过 `showPopup` 在屏幕中央弹出模态 `AlertDialog`，仅提供单个 `OK` 确认按钮，未设置“取消”“跳过”或“暂不开启”按钮。
  2. 对话框内置英/中/德多语种统一分步引导模板，明确要求用户前往系统设置开启无障碍权限。
  3. 同步在 `AccessActivity.onKeyDown` 中拦截并吞噬系统的物理返回键（Back）与菜单键（Menu），剥夺用户通过常规按键退出诱导弹窗的路径，迫使其点击 `OK` 跳转系统无障碍设置。
* **真实诱骗原话 / 界面文案**：

> **【端内全屏 AlertDialog 诱导弹窗（实机运行英文界面原文）】**
> * `"Please enable accessibility permissions to use test:\nSelect Downloaded apps → test → allow"`（请启用无障碍权限以使用 test：选择 已下载的应用 → test → 允许）
> * 唯一操作按钮：`"OK"`（确定）

> **【内置多语种统一分步引导模板（DEX 字符串实提原文）】**
> * 英文模板：`"Please enable accessibility permissions to use {APPNAME}: Select Downloaded apps → {APPNAME} → Allow"`（请启用无障碍权限以使用 {APPNAME}：选择 已下载的应用 → {APPNAME} → 允许）
> * 简体中文模板：「请开启辅助功能权限，以便于使用 {APPNAME} 功能:」

![阶段 2 实景（本机实拍）：AccessActivity 全屏单按钮白色 AlertDialog 弹窗，显示绿色 Android 图标与标题 test、英文分步指引文案及唯一 OK 确认按钮](../../../../assets/samples/android/4defa1f795d6_raw_frame.png)

#### 阶段 3：系统无障碍列表诱导与高危全控权限授权

* **行为序列与强迫交互**：
  1. 用户点击 `OK` 后，应用跳转至 Android 系统“Accessibility（无障碍）”设置列表页，`DOWNLOADED APPS` 栏下展示无障碍服务条目 `Test Service`（当前状态 `Off`）。
  2. 点入 `Test Service` 服务详情页，可见 `Use Test Service` 开关、`Test Service shortcut`（`Off`），且服务说明区直接显示 `"No description provided."`（未提供任何用途说明）。
  3. 当用户尝试打开 `Use Test Service` 开关时，系统弹出高危权限警告对话框，明示该服务将获得查看与控制屏幕（读取屏幕内容并在其他应用上层显示内容）以及执行操作（追踪交互并代为操作应用）的完全控制权，提供 `Allow` 与 `Deny` 两个选项。
  4. 在真机动态测试中点击 `Deny` 拒绝授权后，+2.0 秒至 +10.5 秒观察窗内应用未发生崩溃或弹窗死循环重拉，停留在桌面呈降级驻留状态。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表与服务详情页呈现文案】**
> * 服务列表条目名称：`"Test Service"`（测试服务）
> * 服务用途说明区：`"No description provided."`（未提供说明）
> * 底部辅助按钮文案：`"Enable Test Service"`（启用 Test Service）

> **【系统高危权限确认弹窗（含攻击者服务名）】**
> * `"Allow Test Service to have full control of your device?"`（是否允许 Test Service 完全控制您的设备？）

![阶段 3 实景（本机实拍）：8 帧真机 UTG 完整流转图，依次记录 AccessActivity 弹窗、系统无障碍列表页（Test Service Off）、服务详情页（No description provided.）、系统全控高危警告弹窗（Allow/Deny）及点击 Deny 后回退桌面降级驻留过程](../../../../assets/samples/android/4defa1f795d6_utg_storyboard.png)

#### 阶段 4：获权后自动确认、防撤权反卸载与隐私权限收割

* **行为序列与强迫交互**：
  1. 一旦用户在前序弹窗点击 `Allow` 授予无障碍权限，尽管静态配置中声明 `canRetrieveWindowContent=False`，但无障碍服务 `com.example.mmm.Services.Access.onAccessibilityEvent` 在运行期获权后仍会执行自动点击确认操作，并向系统发送全局返回指令 `GLOBAL_ACTION_BACK`，主动阻断用户进入设置页面撤销权限或卸载应用。
  2. 结合清单中申请的 `BIND_DEVICE_ADMIN` 及 `CALL_PHONE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`SYSTEM_ALERT_WINDOW` 等高危权限，在获权后具备短信拦截转发、通讯录窃取、通话操控及跨应用悬浮窗覆盖能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制与包体结构**：未加壳标准 APK（包体大小 `4,261,423` 字节），内含 18 个未加壳 DEX 文件（总计 `7,948,444` 字节），无商用加壳特征；`AndroidManifest.xml` 共声明 24 项权限，包含标准 Cerberus 源码包路径 `com.example.mmm.*`。
* **无障碍与设备管理静态特征**：
  * 无障碍服务组件：`com.example.mmm.Services.Access`，声明 `BIND_ACCESSIBILITY_SERVICE`，静态能力位为 `canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`，监听范围未限定 `packageNames`（全局通配）。
  * 设备管理组件：声明 `BIND_DEVICE_ADMIN` 用于强化卸载阻力。
  * 共现高危权限：`CALL_PHONE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`。
* **核心代码锚点**：
  * 后台轮询服务：`com.example.mmm.Services.srvWhileWorker.onHandleIntent`（1 秒周期轮询无障碍状态）。
  * 强迫交互窗口：`AccessActivity.showPopup`（构建仅含 `OK` 的全屏 `AlertDialog`）、`AccessActivity.onKeyDown`（吞噬返回键与菜单键）、`AccessActivity$1.onClick`（跳转无障碍设置）。
  * 获权驻留与反卸载：`com.example.mmm.Services.Access.onAccessibilityEvent`（自动点击授权确认并调用 `GLOBAL_ACTION_BACK` 阻断撤权与卸载）。
  * 控件树文本特征：引导弹窗及模板均为常规可读明文，DEX 中明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无外部网页报告（本案为本地在野 APK 静态逆向与真机 UTG 实测档案）。
* **真实下载样本**：
  * 完整 SHA-256：`4defa1f795d69d38168bffecbc19f571c61a095862713fd91cb646f344ef53c0`
  * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_4defa1f795d69d38.apk`
  * 本地磁盘原样路径：[Cerberus__4defa1f795.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Cerberus__4defa1f795.apk)
  * 真机 UTG 实测目录：[Cerberus__4defa1f795](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Cerberus__4defa1f795)
