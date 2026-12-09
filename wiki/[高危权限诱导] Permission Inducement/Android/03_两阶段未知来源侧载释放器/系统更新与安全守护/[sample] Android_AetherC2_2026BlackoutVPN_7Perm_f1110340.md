# [sample] Android AetherC2 7 权限零无障碍投放器 Ricardo（BadPack 篡改 + 假 Google Play Services 更新 + BlackoutVpnService 流量黑洞实样）

* **攻击类型**：高危权限诱导 · 零无障碍一阶段释放器与本地 VPN 流量黑洞阻断（借瑞士电商 `Ricardo` 桌面伪装与多语种假 Google Play Services 更新界面，诱导开启 `BlackoutVpnService` 阻断安全软件通信并投递二阶段远控）
* **活跃时间与地区**：`2026-12-05`（首次捕获） · 面向欧洲多语种用户（内置英语、德语、斯洛伐克语假更新界面，伪装瑞士电商平台 `Ricardo`） · 与同日捕获的二阶段主体 `4e1e5af3` 构成 `AetherC2` 双阶段投放—远控闭环（无具体受害人数或涉案金额披露）
* **涉事软件与样本**：
  * **伪装应用 / 桌面名**：`Ricardo`（原始文件名 `ricardo.apk`，体积 `14,534,523` 字节；情报记录包名 `com.nieicfs.eksuq`，`SDK 33`）；运行期在界面内伪装为 `Google Play Services`（开发者署名 `Google LLC`）
  * **恶意家族**：`AetherC2`
  * **签名证书主体**：`CN=np, OU=np, O=np, L=南京, ST=江苏, C=中国`
  * **高危权限与关键组件**：情报记录仅声明 `7` 项权限（零无障碍服务），内含自定义 `BlackoutVpnService`（本地 `VpnService` 黑洞）；DEX 命中 `keyguard_pin_check` 与 `webview_js_interface`（注：因样本存在 `BadPack` ZIP 结构篡改，标准自动化静态解析器在未修复头部前会报错中止）
  * **样本 SHA-256**：`f1110340ebd515e0b2d8f2e6ca3412e254d7af25c72a9edceaa6ee01cd8fc279`
  * **本地样本归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AetherC2_f1110340ebd5_f1110340ebd515e0b2d8f2e6ca3412e254d7af25c72a9edceaa6ee01cd8fc279.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AetherC2_f1110340ebd515e0.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒瑞士电商 Ricardo 外观实现低权限侧载落地

* **行为序列与强迫交互**：
  1. 攻击者将一阶段极简投放器打包为 `ricardo.apk`（桌面显示名 `Ricardo`），对外伪装为瑞士知名电商平台，在 `AndroidManifest.xml` 中仅申请 `7` 项权限且完全不声明无障碍服务，以低权限外观降低受害者与终端安全扫描的戒心。
  2. 同时，攻击者对 APK 的 ZIP 扩展字段实施 `BadPack` 篡改（扩展字段 `2e2e` 异常尺寸），使常规静态分析工具与自动化解压脚本在扫描阶段报错失败。
* **真实诱骗原话 / 界面文案**：原文未披露侧载投递渠道（如钓鱼短信或网页）的具体引流文案。

#### 阶段 2：端内切换高仿 Google Play Services 商店详情页诱导点击更新

* **行为序列与强迫交互**：
  1. 受害者安装并启动 `Ricardo` 后，应用并未进入任何电商购物界面，而是以英语、德语或斯洛伐克语等多语种展示高仿 `Google Play Services` 更新界面（模拟 Google Play 商店详情页样式，显示 `Google LLC`、`Tools & OS`、`Update available`、`4.3 ★`、`12 billion reviews`、`+10B Downloads worldwide` 及大号蓝色 `Update` 按钮与伪造系统宣传截图）。
  2. 受害者点击 `Update` 后，应用进一步遵循两阶段释放器路径，引导用户前往系统设置放行「允许安装未知应用（Allow from this source）」以静默安装二阶段高危主体（如配对的 `4e1e5af3` 远控包）。
* **真实诱骗原话 / 界面文案**：

> **【假 Google Play 商店详情页界面文案（本样本真机/模拟器实采）】**
> * `"Google Play Services"` / `"Google LLC"` / `"Tools & OS"` / `"Update available"`（Google Play 服务 / Google LLC / 工具与系统 / 有可用更新）
> * `"4.3 ★"` / `"12 billion reviews"` / `"PEGI 3 Everyone"` / `"+10B Downloads worldwide"` / `"Update"`（4.3 星 / 120 亿条评价 / PEGI 3 所有人 / 全球下载量超 100 亿次 / 更新）
> * `"Google Play services Keeps your apps running smoothly"`（Google Play 服务让您的应用流畅运行）
> * `"Security at the core Protecting your data and your device."`（安全为核心：保护您的数据与设备。）

![阶段 2 实景（本机实拍）：Ricardo 启动后呈现的高仿 Google Play 商店 Google Play Services 更新详情页，伪造 Google LLC 署名、120 亿评价与 Update 按钮诱导点击](../../../../assets/samples/android/f1110340ebd5_emu_step1.png)

![阶段 2 机制参照（本机实拍同类样本 545fb5d571ca UTG 序列）：展示两阶段释放器在诱导更新后流转至系统 Install unknown apps 页放行 Allow from this source 开关的标准交互路径](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 3：诱导开启 BlackoutVpnService 流量黑洞阻断防护与远控接管

* **行为序列与强迫交互**：
  1. 在伪装更新过程中，投放器调用内置的 `BlackoutVpnService` 请求用户确认建立本地 VPN 连接。
  2. 一旦本地 VPN 生效，恶意软件将安全软件与风控服务流量导入黑洞阻断谷歌安全防护与风险上报，同时借助 `keyguard_pin_check` 与 `webview_js_interface` 配合释放落地后的二阶段 `AetherC2` 远控主体（`4e1e5af3`）完成设备持久化控制与凭据窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段 `BlackoutVpnService` 弹窗之前的额外自定义说明文案。

---

### 真实样本静态逆向与代码对抗特征

* **`BadPack` ZIP 结构篡改对抗（静态解析边界）**：
  * 本地落盘文件为 `14,534,523` 字节的 `PK` 头 ZIP/APK（SHA-256 精确匹配 `f1110340ebd515e0b2d8f2e6ca3412e254d7af25c72a9edceaa6ee01cd8fc279`），但 ZIP 头部扩展字段被故意篡改，导致标准解析器立即报 `Corrupt extra field 2e2e (size=14439)` 错误并中止提取 Manifest 与 DEX。
* **情报提取与同族特征**：
  * 根据前期解包/情报档案记录，该包内部包名为 `com.nieicfs.eksuq`（`SDK 33`，`7` 项权限，无无障碍服务），注册了特征性类名 `BlackoutVpnService`，DEX 命中 `keyguard_pin_check` 与 `webview_js_interface`。
  * 签名证书采用默认/测试占位信息：`Common Name: np, Organizational Unit: np, Organization: np, Locality: 南京, State/Province: 江苏, Country: 中国`。
  * 与同日捕获的 `4e1e5af3` 构成 `AetherC2`「低权限 VPN 黑洞投放器 → 44 权限西里尔同形字远控主体」双阶段协同架构。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无外部独立网页报道（本案为 MalwareBazaar 在野捕获单包实样解析）。
* **真实下载样本**：
  * MalwareBazaar 样本档案：[f1110340ebd515e0b2d8f2e6ca3412e254d7af25c72a9edceaa6ee01cd8fc279](https://bazaar.abuse.ch/sample/f1110340ebd515e0b2d8f2e6ca3412e254d7af25c72a9edceaa6ee01cd8fc279/)
  * 完整 SHA-256：`f1110340ebd515e0b2d8f2e6ca3412e254d7af25c72a9edceaa6ee01cd8fc279`
  * 本地加密归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/AetherC2_f1110340ebd5_f1110340ebd515e0b2d8f2e6ca3412e254d7af25c72a9edceaa6ee01cd8fc279.zip`
  * 本地解包实样：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AetherC2_f1110340ebd515e0.apk`
