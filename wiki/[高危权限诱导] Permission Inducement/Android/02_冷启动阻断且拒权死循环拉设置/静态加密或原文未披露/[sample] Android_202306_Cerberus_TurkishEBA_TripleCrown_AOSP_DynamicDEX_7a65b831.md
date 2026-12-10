# [sample] Android 2023-06 Cerberus 仿土耳其教育部网课应用 EBA（三冠权限组件 + AOSP 测试钥 + 动态 DEX 实样）

* **攻击类型**：高危权限诱导 · 仿冒国家级政务教育平台诱骗侧载与 Android 三冠王（无障碍 + 设备管理器 + 通知监听）银行木马
* **活跃时间与地区**：2023-06-14 捕获 · 针对土耳其学生、家长及本地网银用户
* **涉事软件与样本**：
  * **伪装应用名**：`EBA`（冒充土耳其教育部官方在线教育平台 *Eğitim Bilişim Ağı*）
  * **恶意家族**：`Cerberus`（`Cerberus-Banker`）
  * **原始样本文件名 / 大小**：`EBA (1).apk` / `2,402,916` bytes
  * **包名与随机词组合特征**：`bamboo.orbit.notable`（三词随机组合包名与官方教育品牌 `EBA` 明显错配，`targetSdk=29`、`minSdk=20`）
  * **签名证书**：泄露的 AOSP 测试密钥（2008–2035，`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`，SHA-256：`A4 0D A8 0A 59 D1 70 CA A9 50 CF 15 C1 8C 45 4D 47 A3 9B 26 98 9D 8B 64 0E CD 74 5B A7 1B F5 DC`）
  * **高危权限与三冠组件**：`AndroidManifest.xml` 实测声明 33 项权限（早期摘要统计 20 项），集齐 `AccessibilityService`（`BIND_ACCESSIBILITY_SERVICE`）+ `DeviceAdminReceiver`（`BIND_DEVICE_ADMIN`）+ `NotificationListenerService` 三冠系统组件，并含 `READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`；DEX 命中 `dynamic_dex_loader` 与 `webview_js_interface`
  * **SHA-256**：`7a65b831c9f781e49c47393345bbe2ffff6859a608b9a5413d7f3b76683ff178`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Cerberus-Banker_7a65b831c9f7_7a65b831c9f781e49c47393345bbe2ffff6859a608b9a5413d7f3b76683ff178.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus-Banker_7a65b831c9f781e4.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：政务教育刚需更新诱饵引流

* **行为序列与强迫交互**：
  1. 攻击者以土耳其教育部官方网课平台 `EBA`（*Eğitim Bilişim Ağı*）必须更新客户端为由，面向学生和家长群体投放伪装安装包 `EBA (1).apk`（2.40 MB）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 以学生和家长必须更新 `EBA` 网课软件为饵诱导下载安装包。

#### 阶段 2：诱导侧载与载荷释放

* **行为序列与强迫交互**：
  1. 受害者侧载安装 `bamboo.orbit.notable`（由泄露 AOSP 测试钥签名）。
  2. 运行后样本通过内置 `dynamic_dex_loader` 原语动态加载并释放 `Cerberus` 核心银行木马载荷模块。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内阻断弹窗诱导三冠王权限授权

* **行为序列与强迫交互**：
  1. 样本以单步显性借口阻断弹窗（类似系统更新或安全故障告警语境）迫使受害者前往系统设置，若拒绝或退回则阻断正常使用并反复弹出提示。
  2. 依次诱导受害者开启无障碍服务（`AccessibilityService`）、设备管理器（`DeviceAdminReceiver`）与通知监听服务（`NotificationListenerService`）三大高危组件，利用设备管理器阻断后续卸载与撤权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（参考实景 · 同行为序列机制参照）：同序列以系统安全/更新告警弹窗引导前往开启高危权限的 8 步真机 UTG 流转参照（非本样本自身界面，画面为 DR.SECURITY 扫描告警页 RISKY/IN DANGER 及 ENABLE NOW 跳转无障碍流程）](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

#### 阶段 4：网银覆盖注入与 2FA 验证码窃取

* **行为序列与强迫交互**：
  1. 获权后，样本结合 `webview_js_interface` 与内嵌 15 份 HTML/JS 资产投射银行覆盖窗口，诱导受害者输入土耳其本地网银账号与凭据。
  2. 同步利用短信读写权限（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`）与通知监听权限截获银行 2FA 动态验证码及通讯录数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **DEX 结构与加载特征**：
  * 磁盘实测 APK 含 1 个主 `classes.dex`（`3,779,764` 字节，`packer_hits` 为空，无商用加壳特征），同时在 DEX 中命中 `dynamic_dex_loader` 与 `webview_js_interface` 原语，用于在运行期加载核心银行注入逻辑。
  * 包内静态资源包含 15 份内嵌 HTML/JS 资产。
* **三冠王权限与系统组件配置**：
  * `AndroidManifest.xml` 实测声明 33 项权限，组件标记 `Accessibility=1`、`DeviceAdmin=1`、`NotificationListener=1`、`Launchers=1`。
  * 明文命中权限与组件：`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`。
* **伪装与签名特征**：
  * 应用显示名称 `EBA`，包名 `bamboo.orbit.notable`（无语义随机三词组合）。
  * 签名证书直接采用泄露的 AOSP 测试密钥（2008–2035，`CN=Android, O=Android, Email=android@android.com`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原存档未关联外部网页报告 URL（本档案依据本地捕获实样静态逆向归档整理）。
* **真实下载样本**：
  * MalwareBazaar 来源池（`live_malwarebazaar`，情报标签：`apk, banker, Cerberus, dropper, signed, trojan.hqwar, Trojen`）｜SHA-256：`7a65b831c9f781e49c47393345bbe2ffff6859a608b9a5413d7f3b76683ff178`
  * 本地样本总库原始归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Cerberus-Banker_7a65b831c9f7_7a65b831c9f781e49c47393345bbe2ffff6859a608b9a5413d7f3b76683ff178.zip`
  * 本地样本总库解包载荷：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus-Banker_7a65b831c9f781e4.apk`
  * 本地语料库索引：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7a65b831c9f781e4\7a65b831c9f781e49c47393345bbe2ffff6859a608b9a5413d7f3b76683ff178.apk`
