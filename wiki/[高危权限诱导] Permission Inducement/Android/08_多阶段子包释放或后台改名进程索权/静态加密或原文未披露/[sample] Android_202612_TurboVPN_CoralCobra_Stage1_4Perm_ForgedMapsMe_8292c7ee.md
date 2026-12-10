# [sample] Android 2026-12 TurboVPN CoralCobra 一阶段极简投放器（零无障碍 + 未知来源安装拆盾实样）

* **攻击类型**：高危权限诱导 · 两阶段极简一阶段投放器（Zero-A11y Dropper）与高仿 Google Play 强制更新诱导
* **活跃时间与地区**：首次捕获日期 `2026-12-06` · 俄语界面强制更新诱导（与同包名族 `com.lnyxhmys.*` 二阶段 36 权限 `TurboVPN` 样本 `d0dd92b2` 构成完整两阶段闭环）
* **涉事软件与样本**：
  * **伪装应用与包名**：`TurboVPN`（版本 `1.0`，包名 `com.lnyxhmys.service.v33850d4e`，`targetSdk=34`，`minSdk=21`，`Launchers=1`）
  * **恶意家族与原始文件**：`TurboVPN-CoralCobra-Stage1`；原始交付文件 `TurboVPN_CoralCobra_Stage1_Dropper_8292c7ee91ac.apk`（`672,596` 字节，情报标签 `apk, BadPack, banker, CoralCobra, dropper, signed`）
  * **签名证书**：签名条目 `META-INF/DEBUG.RSA`；核心档案记录其伪造俄罗斯莫斯科 `MAPS.ME` 证书主体 `CN=MAPS.ME, OU=MapsMe, O=MapsMe, L=Moscow, ST=RU, C=RU`（签发时间 `2015-09-10`，有效期 `2015–2043`，证书 SHA-256：`96 D6 28 81 78 B0 1B 86 9B D3 FF BF 95 B3 3B EE DE 23 01 68 DF 88 2A 1D 7A 4B B2 8B 85 34 59 F4`）
  * **高危权限与组件**：无无障碍服务声明（`Accessibility=0`、`DeviceAdmin=0`、`NotificationListener=0`、`HCE_NFC=0`、`VpnService=1`）；Manifest 实测声明 5 项权限：`BIND_VPN_SERVICE`、`INTERNET`、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`、`REQUEST_INSTALL_PACKAGES`（核心档案标注为 4 项基础权限）
  * **SHA-256**：`8292c7ee91ac5233901895aa95e1bf3d2c28d71704194b6a66fdd0ef6a28fc59`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/TurboVPN-CoralCobra-Stage1_8292c7ee91ac_8292c7ee91ac5233901895aa95e1bf3d2c28d71704194b6a66fdd0ef6a28fc59.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TurboVPN-CoralCobra-Stage1_8292c7ee91ac5233.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（极简免费 VPN 伪装规避初审）

* **行为序列与强迫交互**：
  1. 攻击者以常见加速工具 `TurboVPN` 为伪装载体分发一阶段投放器（`com.lnyxhmys.service.v33850d4e`），刻意剥离无障碍服务声明并使 `ARSC` 资源表中不含诱导文本（`arsc_lures=[]`），以极少权限集与极小代码体积规避分发审查与权限阈值告警。
* **真实诱骗原话 / 界面文案**：原文未披露外部引流渠道话术。

#### 阶段 2：诱导进入与安装落地（正常桌面图标入驻）

* **行为序列与强迫交互**：
  1. 受害者安装该一阶段 `TurboVPN`（版本 `1.0`），应用保留常规桌面入口（`Launchers=1`）且不立即触发敏感无障碍弹窗，降低了用户安装后的初始戒心。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与权限授权（高仿 Google Play 俄语强制更新 + 「允许安装未知应用」拆盾）

* **行为序列与强迫交互**：
  1. 应用启动后展示高仿 `Google Play` 深色界面（顶部栏显示 `← Google Play`，中间展示钥匙图标与 `TurboVPN` 标题及「有可用更新」徽标），以“存在强制更新，需更新应用才能继续”为由阻断正常使用，诱导用户点击底部蓝色「Обновить（更新）」按钮。
  2. 用户点击更新按钮后，应用利用 `REQUEST_INSTALL_PACKAGES` 权限拉起 Android 系统「Install unknown apps（安装未知应用）」设置页面，诱导用户为 `TurboVPN 1.0` 开启「Allow from this source（允许来自此来源的应用）」开关，完成安装来源拆盾。
* **真实诱骗原话 / 界面文案**：

> **【本样本实拍界面真实文案（图 1：高仿 Google Play 俄语强制更新页）】**
> * `"Доступно обновление"`（有可用更新）
> * `"Доступно обязательное обновление через Google Play. Обновите приложение, чтобы продолжить."`（Google Play 上有强制更新可用。请更新应用以继续。）
> * `"Обновление через Google Play"`（通过 Google Play 更新）
> * `"Обновить"`（更新）

![阶段 3 实景（本机实拍）：高仿 Google Play 深色界面显示 TurboVPN 俄语强制更新提示与蓝色「Обновить」按钮](../../../../assets/samples/android/8292c7ee91ac_emu_step1.png)

![阶段 3 实景（本机实拍）：点击更新后跳转至 Android 系统「Install unknown apps」设置页，诱导开启 TurboVPN 1.0「Allow from this source」开关](../../../../assets/samples/android/8292c7ee91ac_emu_step2.png)

#### 阶段 4：窃密、盗刷与收割（`PackageInstaller$Session` 释放二阶段 36 权限银行木马）

* **行为序列与强迫交互**：
  1. 一旦获得「允许安装未知应用」权限，样本即调用 DEX 内的 `package_installer_session` 原语（结合 `webview_js_interface`），在后台释放并部署同包名族（`com.lnyxhmys.*`）二阶段高权隐身主体 `com.lnyxhmys.mrndmdj`（SHA-256 前缀 `d0dd92b2`，Android 16、36 项权限、零桌面图标），进而展开后续网银劫持与窃密收割。
* **真实诱骗原话 / 界面文案**：原文未披露二阶段释放后话术。

---

### 真实样本静态逆向与代码对抗特征

* **极简零无障碍轮廓**：落盘 APK 总大小 `672,596` 字节，压缩包仅含 13 个条目，单个明文可读 `classes.dex` 仅 `39,300` 字节，无 `.so` 动态库与加壳特征（`packer_hits` 为空），`urls` 字段为空且 `arsc_lures=[]`。Manifest 不包含 `BIND_ACCESSIBILITY_SERVICE` 或 `AccessibilityService`，仅声明 `BIND_VPN_SERVICE`、`INTERNET`、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`、`REQUEST_INSTALL_PACKAGES`。
* **核心投放原语与同族闭环**：DEX 仅保留 `package_installer_session` 与 `webview_js_interface` 两类关键原语；其包名 `com.lnyxhmys.service.v33850d4e` 与同批次捕获的 36 权限二阶段 `TurboVPN` 实样 `com.lnyxhmys.mrndmdj`（`d0dd92b2`）共享 `com.lnyxhmys.*` 包名前缀，形成清晰的一/二阶段实样闭环。
* **证书异常与调试签名条目**：压缩包签名条目为 `META-INF/DEBUG.RSA`；样本档案记录其证书主体冒用俄罗斯莫斯科老牌导航软件 `MAPS.ME` 信息（`CN=MAPS.ME, OU=MapsMe, O=MapsMe, L=Moscow, ST=RU, C=RU`，2015-09-10 签发），与 `TurboVPN` 应用身份存在明显矛盾。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇为本地在野捕获单包实样逆向分析档案，关联背景事件：`[事件] 911 S5僵尸网络伪装MaskVPN与DewVPN免费加速器诱导批准VpnService沦为犯罪代理案`）
* **真实下载样本**：
  * 情报来源：`live_malwarebazaar`（首次捕获日期 `2026-12-06`，情报标签 `apk, BadPack, banker, CoralCobra, dropper, signed`）
  * 完整 SHA-256：`8292c7ee91ac5233901895aa95e1bf3d2c28d71704194b6a66fdd0ef6a28fc59`
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/TurboVPN-CoralCobra-Stage1_8292c7ee91ac_8292c7ee91ac5233901895aa95e1bf3d2c28d71704194b6a66fdd0ef6a28fc59.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TurboVPN-CoralCobra-Stage1_8292c7ee91ac5233.apk`
