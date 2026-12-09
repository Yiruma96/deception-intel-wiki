# [sample] SharkBot 假清理工具 Phone AID 借垃圾通知清理诱骗通知监听与二阶段投放分析（com.sidalistudio.developer.app / 844efcee）

* **攻击类型**：高危权限诱导 · Android 假清理工具诱骗通知监听（`NotificationListener`）与 Session 二阶段 Dropper
* **活跃时间与地区**：2025–2026 年在野捕获（MalwareBazaar 收录样本） · 目标平台 Android · 单包实测样本
* **涉事软件与样本**：
  * 恶意家族：SharkBot
  * 伪装应用名与包名：`Phone AID, Cleaner, Booster`（`com.sidalistudio.developer.app`，`minSdk=21 -> targetSdk=30`，约 `16.5 MB`）
  * 伪造签名证书：`Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California`
  * 高危权限（Manifest 零无障碍服务声明，实测列有 28 项权限，原档案摘要另注 33 项口径）：`BIND_NOTIFICATION_LISTENER_SERVICE`、`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`PACKAGE_USAGE_STATS` 等敏感项，并含拼写异常权限 `FOREFGROUND_SERVICE`
  * 样本哈希与总库路径：SHA-256 `844efceeeeff73da35ac13c217ad5723c456ecec01fada7f92b9203fc29e7dcd` · 本地样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SharkBot_844efceeeeff_844efceeeeff73da35ac13c217ad5723c456ecec01fada7f92b9203fc29e7dcd.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_844efceeeeff73da.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高仿手机清理工具界面伪装与「零无障碍」入驻

* **行为序列与强迫交互**：
  1. 样本伪装为常规手机清理与杀毒应用 `"Phone AID, Cleaner, Booster"`（包名 `com.sidalistudio.developer.app`）。
  2. 真机/模拟器实采显示，应用首页设计为高度仿真的系统清理仪表盘：顶部提供 `Home`、`Clean up`、`Boost`、`Cool down`、`Pin`、`Game` 快捷入口，中部展示 `41% Memory used`、`7% Storage used` 圆形占用统计以及 `Junk files`、`CPU Cooler`、`Phone boost`、`Antivirus`、`Power Saving`、`Game Booster` 六项工具按钮，并在 `Personal` 菜单页展示「已保护手机 1 天」以及 `Settings`、`Feedback`、`Upgrade`、`Other application`、`Share`、`Like us on Facebook` 等常规设置项，底部预留广告位，以此降低用户戒心。
  3. 与直接声明无障碍服务的银行木马不同，该一阶段包在 `AndroidManifest.xml` 中刻意不声明 `BIND_ACCESSIBILITY_SERVICE` / `AccessibilityService`，规避针对无障碍权限的静态审计。
* **真实诱骗原话 / 界面文案**：

> **【伪装清理工具主界面与个人菜单文案（本机实拍画面）】**
> * `"Phone AID, Cleaner, Booster has protected your phone 1 day(s)"`（Phone AID, Cleaner, Booster 已保护您的手机 1 天）
> * `"41% Memory used / 7% Storage used / Junk files / CPU Cooler / Phone boost / Antivirus / Power Saving / Game Booster"`（已用内存 41% / 已用存储 7% / 垃圾文件 / CPU 降温 / 手机加速 / 杀毒 / 省电 / 游戏加速）

![阶段 1 实景（本机实拍）：Phone AID, Cleaner, Booster 伪装清理工具主界面，显示 41% Memory used、7% Storage used 仪表盘及 Junk files、Antivirus 等功能图标](../../../../assets/samples/android/844efceeeeff_emu_step1.png)

![阶段 1 实景（本机实拍）：Phone AID, Cleaner, Booster 个人中心（Personal）菜单页，展示「已保护手机 1 天」提示及 Settings、Feedback、Upgrade 等常规功能选项](../../../../assets/samples/android/844efceeeeff_emu_step2.png)

#### 阶段 2：借「一键清理垃圾通知」话术骗取 `NotificationListener` 通知监听权限

* **行为序列与强迫交互**：
  1. 在清理功能链路中，应用通过资源字符串 `Notificationbarcleanup_Guide1` 抛出极具迷惑性的「通知栏垃圾清理」引导，诱导用户点击 `"Enable now"` 按钮。
  2. 点击后触发 DEX 内的 `notif_listener_jump` 逻辑，直接跳转至系统「通知使用权」授权页，诱使用户开启 `BIND_NOTIFICATION_LISTENER_SERVICE` 权限。
  3. 该权限一旦获批，木马即可借「整理垃圾通知」之名合法读取设备收到的全部通知内容，从而直接拦截银行短信通知与一次性验证码（OTP）。
* **真实诱骗原话 / 界面文案**：

> **【通知栏清理引导原文（资源字符串 `Notificationbarcleanup_Guide1`）】**
> * `"Sort out spam notifications and clear them in one tap"`（整理垃圾通知并一键清除）
> * `"Enable now"`（立即启用）

#### 阶段 3：暗藏 `PackageInstaller.Session` 二阶段投放与无障碍引导储备

* **行为序列与强迫交互**：
  1. 除窃取通知权限外，样本同时持有 `REQUEST_INSTALL_PACKAGES` 权限并在 DEX 中内嵌 `package_installer_session`、`dynamic_dex_loader` 与 `accessibility_permission` 引导字符串。
  2. 在获权驻留或满足下发条件后，一阶段释放器即可通过安装器会话（`PackageInstaller.Session`）引导用户安装二阶段完整 SharkBot ATS 自动转账木马，并结合 DEX 中保留的 `a11y_find_by_text`、`keyguard_pin_check` 与 `webview_js_interface` 接口展开后续无障碍自动填单与凭据窃密（纯静态包内未包含 HTML 弹窗或网页密码框资产，仅存单串 `password` 文本）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体完整引导句（仅静态检出 `accessibility_permission` 引导标识串及单一 `password` 关键字）。

---

### 真实样本静态逆向与代码对抗特征

* **二进制与资源边界**：约 `16.5 MB` 未加壳单 DEX APK，无商用加壳命中；包内 `html_assets` 为空，未内置 HTML 钓鱼页面或网页弹窗密码框资产。
* **伪造签名证书**：`Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California`。
* **清单权限与异常项**：
  * `AndroidManifest.xml` 实测含 28 项权限（原档案摘要另注 33 项口径），零无障碍声明（无 `BIND_ACCESSIBILITY_SERVICE` / `AccessibilityService`）。
  * 保留高敏权限：`BIND_NOTIFICATION_LISTENER_SERVICE`、`REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`PACKAGE_USAGE_STATS`；另存在拼写异常的权限残留 `FOREFGROUND_SERVICE`。
* **DEX 敏感 API 与引导锚点**：
  * 敏感 API 命中：`a11y_find_by_text`、`dynamic_dex_loader`、`keyguard_pin_check`、`notif_listener_jump`、`package_installer_session`、`webview_js_interface`。
  * 诱骗资源串：`Notificationbarcleanup_Guide1: "Sort out spam notifications and clear them in one tap"`、`"Enable now"`、`accessibility_permission`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实样单包逆向分析档案，未关联独立外部网页报告（归属事件可参阅本地维基 `[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马`）。
* **真实下载样本**：
  * MalwareBazaar 收录样本（`SharkBot`），完整 SHA-256：`844efceeeeff73da35ac13c217ad5723c456ecec01fada7f92b9203fc29e7dcd`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SharkBot_844efceeeeff_844efceeeeff73da35ac13c217ad5723c456ecec01fada7f92b9203fc29e7dcd.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SharkBot_844efceeeeff73da.apk`（历史本地落盘对照路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\844efceeeeff73da\844efceeeeff73da35ac13c217ad5723c456ecec01fada7f92b9203fc29e7dcd.apk`）
