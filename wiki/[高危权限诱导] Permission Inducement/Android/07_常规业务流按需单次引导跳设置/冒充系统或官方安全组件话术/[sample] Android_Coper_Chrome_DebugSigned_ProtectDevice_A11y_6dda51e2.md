# [sample] Android_Coper_Chrome_DebugSigned_ProtectDevice_A11y_6dda51e2（2023 Coper 仿 Chrome 银行木马：34 项高危权限、Debug 签名与保护设备无障碍诱导实样）

* **攻击类型**：Android 移动银行木马（`Coper`）· 仿冒 `Chrome` 更新侧载 + 「保护设备」无障碍授权诱导 + 后台保活与三组件联合窃密
* **活跃时间与地区**：2023-08-18（首次捕获归档）· 英文环境通用投放 · 在野单包实样分析，未披露感染规模与涉案金额
* **涉事软件与样本**：
  * **伪装应用与品牌**：`Chrome`（原始交付文件名 `update.apk`，应用名与无障碍服务条目均冒用 `Chrome` 名称及图标）
  * **恶意家族与包名**：`Coper`（与 `Octo` 家族 `45dbfe5c` 共享同一混淆打包与诱导话术模板）· 包名 `com.fullnamef`（APK 体积 `1,538,627` 字节）
  * **签名证书**：`CN=Android Debug`（默认调试密钥签发）
  * **高危权限与组件**：Manifest 实测声明 `34` 项权限（含无障碍服务、设备管理器 `DeviceAdmin`、通知监听 `NotificationListener`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`），内嵌 `15` 份 HTML/JS 资产及单个未加壳 `classes.dex`（`1,899,844` 字节）
  * **样本 SHA-256**：`6dda51e294cc343b50106676ad5708face3cfc7f16d99f69a34e4b3b85c632cc`（样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Coper_6dda51e294cc_6dda51e294cc343b50106676ad5708face3cfc7f16d99f69a34e4b3b85c632cc.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper_6dda51e294cc343b.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假借 Chrome 更新诱导侧载安装

* **行为序列与强迫交互**：
  1. 攻击者以 `update.apk` 为交付文件名分发恶意安装包，安装后以 `Chrome` 为名称及浏览器图标伪装为正版 Google Chrome 浏览器更新，但其包名 `com.fullnamef` 及签名证书 `CN=Android Debug` 均与谷歌官方无关。
* **真实诱骗原话 / 界面文案**：

> **【原始交付文件名与伪装标识】**
> * `"update.apk"` / `"Chrome"`（伪装浏览器更新包名与应用名称）

#### 阶段 2：后台保活权限请求与顶部「启用服务」通知催促

* **行为序列与强迫交互**：
  1. 在真机/模拟器动态运行期间，样本直接在顶部通知栏投递伪装为 `Chrome`（配警告三角图标）的常驻横幅通知，提示用户立即为 `Chrome` 启用服务。
  2. 同时，木马在辅助功能设置界面上方触发系统级电池优化白名单弹窗，请求允许 `Chrome` 始终在后台运行（提供 `Deny` 与 `Allow` 按钮），以此维持后台保活与防清理能力。
* **真实诱骗原话 / 界面文案**：

> **【本机实拍顶部伪装通知横幅与后台保活系统弹窗原话】**
> * `"Chrome"` / `"Enable service"` / `"Chrome"`（Chrome / 启用服务 / Chrome）
> * `"Let app always run in background?"` / `"Allowing Chrome to always run in the background may reduce battery life. You can change this later from Settings > Apps & notifications."`（允许应用始终在后台运行吗？/ 允许 Chrome 始终在后台运行可能会缩短电池续航时间。您稍后可以在“设置 > 应用和通知”中更改此设置。——按钮：`Deny` / `Allow`）

![阶段 2 实景（本机实拍）：Coper 实样 6dda51e294cc 动态运行第 1 步，顶部置顶「Chrome / Enable service」通知横幅，系统无障碍设置页上方弹出「Let app always run in background?」后台常驻授权弹窗](../../../../assets/samples/android/6dda51e294cc_emu_step1.png)

#### 阶段 3：跳转系统无障碍列表并以「保护设备」话术诱开服务

* **行为序列与强迫交互**：
  1. 木马引导用户进入 Android 系统“Accessibility（无障碍）”设置页；在“DOWNLOADED APPS（已下载的应用）”列表中，恶意服务直接显示为带有正版 Chrome 图标的 `Chrome`（当前状态 `Off`），利用用户对浏览器的信任掩盖真实身份。
  2. 静态资源解析显示，该服务在系统无障碍详情页的说明字段（ARSC 键 `hpdaKyBMLAZ`）配置了“启用此服务以保护您的设备……”的虚假安全防护话术，诱导用户手动开启无障碍授权。
* **真实诱骗原话 / 界面文案**：

> **【静态 ARSC 提取之无障碍服务伪装名与安全防护诱导原话】**
> * `"Chrome"`（系统无障碍列表项服务名，ARSC 单字符键 `a`）
> * `"Enable this service to protect your device..."`（启用此服务以保护您的设备……；ARSC 随机键 `hpdaKyBMLAZ`，样本索引前缀显示为 `"Enable this service to protect your d..."`）

![阶段 3 实景（本机实拍）：Coper 实样 6dda51e294cc 动态运行第 2 步，系统无障碍设置页「DOWNLOADED APPS」列表中可见伪装 Chrome 图标与名称的「Chrome (Off)」待开启条目，顶部仍置顶「Enable service / Chrome」通知横幅](../../../../assets/samples/android/6dda51e294cc_emu_step2.png)

#### 阶段 4：HTML/JS 覆盖层窃密、通知监听与短信拦截

* **行为序列与强迫交互**：
  1. 一旦用户开启无障碍服务，木马同步结合其声明的设备管理器（Device Admin）与通知监听（Notification Listener）权限实现防卸载驻留与全量通知窃听。
  2. 依托包内嵌的 15 份 HTML/JS 资产及 `READ_SMS` / `RECEIVE_SMS` / `SEND_SMS`、`WRITE_SETTINGS` 等高危权限，木马可针对目标金融与银行应用实施覆盖层凭证窃密并拦截短信一次性验证码（OTP）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **跨家族同源 ARSC 字符串混淆模板**：
  * 样本 `classes.dex`（`1,899,844` 字节）明文未命中已知商用加壳器，但在资源表 `resources.arsc` 中采用与 `Octo` 家族（`45dbfe5c`）高度同源的键值设计：单字符键 `a` 存储伪装应用名 `"Chrome"`，11 位随机字母键 `hpdaKyBMLAZ` 存储无障碍诱导说明 `"Enable this service to protect your d..."`。
* **高危权限组合与内嵌网页资产**：
  * `AndroidManifest.xml` 声明 `34` 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`BIND_DEVICE_ADMIN`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`），构成无障碍控制、设备管理防卸载与短信/通知监听三位一体权限闭环。
  * 包内静态检出 `15` 份内嵌 HTML/JS 资产，用于支撑钓鱼覆盖层及诱导交互页面展示。
* **Debug 调试证书与包名错配**：
  * 应用宣称名称为 `Chrome`，但包名为随机生成的 `com.fullnamef`，且使用默认 `CN=Android Debug` 证书签发。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告；本篇为在野单包实样静态逆向与真机动态分析档案，关联主事件档案：[Coper银行木马仿冒应用弹出设置授权指引诱开无障碍窃密截码](../../06_%E5%B8%B8%E8%A7%84%E9%A1%B5%E5%86%85%E5%88%86%E6%AD%A5%E5%9B%BE%E6%96%87%E6%95%99%E8%A7%A3%E9%94%81%E5%8F%97%E9%99%90%E9%97%A8%E7%A6%81/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5B%E4%BA%8B%E4%BB%B6%5D%20Coper%E9%93%B6%E8%A1%8C%E6%9C%A8%E9%A9%AC%E4%BB%BF%E5%86%92%E5%BA%94%E7%94%A8%E5%BC%B9%E5%87%BA%E8%AE%BE%E7%BD%AE%E6%8E%88%E6%9D%83%E6%8C%87%E5%BC%95%E8%AF%B1%E5%BC%80%E6%97%A0%E9%9A%9C%E7%A2%8D%E7%AA%83%E5%AF%86%E6%88%AA%E7%A0%81.md)
* **真实下载样本**：
  * `Coper_6dda51e294cc343b.apk`（原始归档 `Coper_6dda51e294cc_6dda51e294cc343b50106676ad5708face3cfc7f16d99f69a34e4b3b85c632cc.zip`，原始文件名 `update.apk`）：SHA-256 `6dda51e294cc343b50106676ad5708face3cfc7f16d99f69a34e4b3b85c632cc` | 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Coper_6dda51e294cc_6dda51e294cc343b50106676ad5708face3cfc7f16d99f69a34e4b3b85c632cc.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper_6dda51e294cc343b.apk`
