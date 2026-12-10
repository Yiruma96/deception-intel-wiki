# [sample] Android 轻量假冒 Update Google Play 无障碍木马（泄露 AOSP 测试密钥 + 设备保护引导文案实样）

* **攻击类型**：高危权限诱导 · 假冒 Google Play 更新无障碍服务滥用（Accessibility Service Abuse / 单步阻断引导开启）
* **活跃时间与地区**：2025–2026 年捕获 · 地区未披露（面向英语使用环境用户）
* **涉事软件与样本**：
  * 伪装应用名称：`Update Google Play`
  * 应用包名与目标版本：`com.watchandlr`（Target SDK `28`）
  * 签名证书：泄露的 AOSP 公开测试密钥（`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android`）
  * 恶意家族：`FakePlay-A11yTrojan`
  * 样本文件规格：体积 `543,674` 字节（约 543 KB），未加壳标准 APK（含 1 个 DEX，共 `6,752` 字节）
  * 高危权限与组件：`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`（原归档摘要记录 26 项权限，清单字节实测共声明 31 项权限）
  * 样本 SHA-256：`610ebf1037134ef4be64c44846428e71ce30b51aa13a14c459f978531f09722c`
  * 本地样本归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/FakePlay-A11yTrojan_610ebf103713_610ebf1037134ef4be64c44846428e71ce30b51aa13a14c459f978531f09722c.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/FakePlay-A11yTrojan_610ebf1037134ef4.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与伪装身份落地

* **行为序列与强迫交互**：
  1. 攻击者将 543 KB 轻量级恶意 APK 伪装为 `Update Google Play` 分发并诱导用户侧载安装，而其真实包名为毫无关联的 `com.watchandlr`。
  2. 安装包使用互联网公开泄露的 AOSP 测试密钥签发，而非 Google 官方签名证书。
* **真实诱骗原话 / 界面文案**：原文未披露分发渠道（短信或网页）的具体引流文案。

#### 阶段 2：端内伪装安全引导与无障碍服务诱导

* **行为序列与强迫交互**：
  1. 用户启动伪装应用 `Update Google Play` 后，界面在顶部弹出同名通知提示「Enable service / Update Google Play」，同时主页面呈现浅色指引页「Enable Accessibility Service」。
  2. 页面通过分点操作说明要求用户在系统无障碍列表中找到「Update Google Play」并将开关拨至开启状态，下方仅提供显眼的蓝色 `Open Settings` 按钮，未给出跳过或替代功能入口。
  3. 而在无障碍服务的系统级描述中，样本通过混淆资源键 `VqPUrRsy` 存储保护设备诱骗文案，将高危无障碍控制权限包装为保护设备安全的必要组件。
* **真实诱骗原话 / 界面文案**：

> **【模拟器实采应用内引导页与顶部通知英文原话】**
> * `"Enable service"` / `"Update Google Play"`（启用服务 / Update Google Play）
> * `"Enable Accessibility Service"`（启用无障碍服务）
> * `"• Find 'Update Google Play'"`（• 找到 'Update Google Play'）
> * `"• Set switch ON"`（• 将开关设为开启）
> * `"Open Settings"`（打开设置）
>
> **【混淆资源键 `VqPUrRsy` 中的无障碍说明英文原话】**
> * `"Enable this service to protect your device."`（启用此服务以保护您的设备。）

![阶段 2 实景（本机实拍 · 模拟器动态运行首屏）：FakePlay-A11yTrojan（Update Google Play）运行后弹出「Enable Accessibility Service」引导页及顶部同名通知，指示用户查找 Update Google Play 并点击「Open Settings」开启开关](../../../../assets/samples/android/610ebf103713_emu_step1.png)

#### 阶段 3：跳转系统无障碍设置、拒权循环与完全控制设备授权

* **行为序列与强迫交互**：
  1. 用户点击 `Open Settings` 后被直接跳转至系统 `Accessibility`（无障碍）设置列表。
  2. 若用户拒绝开启或直接返回，应用属于单步显性借口阻断弹窗与剥离取消/拒权死循环序列模式，会持续保持诱导提示或循环重弹，直至用户点击进入对应服务条目并打开开关。
  3. 拨动开关后，Android 系统弹出高危二次确认弹窗，提示该服务将「View and control screen（查看和控制屏幕）」以及「View and perform actions（查看和执行操作）」，诱使用户点击 `Allow` 交出设备完全控制权。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍设置与完全控制授权框参照文案】**
> * `"Allow ... to have full control of your device?"`（允许 …… 完全控制您的设备吗？）
> * `"View and control screen — It can read all content on the screen and display content over other apps."`（查看和控制屏幕——它可以读取屏幕上的所有内容并在其他应用上方显示内容。）
> * `"View and perform actions — It can track your interactions with an app or a hardware sensor, and interact with apps on your behalf."`（查看和执行操作——它可以跟踪您与应用或硬件传感器的交互，并代表您与应用进行交互。）

![阶段 3 实景（同序列系统机制参照）：Android 系统无障碍设置列表、服务开关详情页以及「Allow ... to have full control of your device?」高危确认弹窗交互序列参照](../../../../assets/samples/android/69f1433daddd_utg_storyboard.png)

#### 阶段 4：获取高敏权限后的控制、短信窃取与防卸载保活

* **行为序列与强迫交互**：
  1. 一旦用户授予无障碍服务与设备管理员权限（`BIND_DEVICE_ADMIN`），木马即可依托静默保活与防卸载机制阻止用户后续撤权或卸载。
  2. 同时利用 Manifest 中声明的 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 及 `WRITE_SETTINGS` 权限，在后台截获、外传或代发短信验证码并篡改系统设置。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段获权后的额外界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **极简未加壳结构与混淆资源键**：
  * 样本为未加壳标准 APK，全包体积 `543,674` 字节，仅包含 1 个 `6,752` 字节的 DEX 文件，无商用加壳特征。
  * 无障碍引导描述文案刻意存放于无意义混淆资源键 `VqPUrRsy`（`"Enable this service to protect your device."`）中，用以躲避针对常规 `accessibility_service_description` 字段名称的简单检索。
* **身份与签名背离**：
  * 应用显示名为 `Update Google Play`，但包名为 `com.watchandlr`，且使用公开泄露的 AOSP 测试密钥（`CN=Android, OU=Android, O=Android, Email=android@android.com`）签名。
* **Manifest 明文高危权限锚点**：
  * Manifest 与 DEX 明文命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本档案基于本地落盘实样字节取证与模拟器动态采集生成）
* **真实下载样本**：
  * 样本来源：`MalwareBazaar_Live`（`FakePlay-A11yTrojan`）
  * 完整 SHA-256：`610ebf1037134ef4be64c44846428e71ce30b51aa13a14c459f978531f09722c`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/FakePlay-A11yTrojan_610ebf103713_610ebf1037134ef4be64c44846428e71ce30b51aa13a14c459f978531f09722c.zip`（归档密码 `infected`）
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/FakePlay-A11yTrojan_610ebf1037134ef4.apk`
