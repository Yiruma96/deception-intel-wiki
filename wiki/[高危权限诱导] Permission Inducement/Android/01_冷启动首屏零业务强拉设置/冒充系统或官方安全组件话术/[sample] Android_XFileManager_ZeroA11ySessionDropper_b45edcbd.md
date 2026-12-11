# [sample] Android X-File Manager 零无障碍权限 Session 多阶段投放器样本分析（b45edcbd）

* **攻击类型**：高危权限诱导 · 伪装实用工具的多阶段安装投放器（无无障碍绑定 `PackageInstaller.Session` 投放）
* **活跃时间与地区**：2025–2026 年首次捕获（MalwareBazaar 在野样本） · 界面及配置覆盖日语、越南语、韩语、英语等多语种地区
* **涉事软件与样本**：伪装应用名 `X-File Manager` · 包名 `com.victorsoftice.llc` · 目标 SDK 32 · 声明权限 17 项（含 `REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`PACKAGE_USAGE_STATS`、`MANAGE_EXTERNAL_STORAGE`）· 签名证书文件 `BNDLTOOL.RSA`（外源元数据标注 `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View`，离线字节核验中签发主体未作独立验证）· 恶意家族 `SessionDropper-Anatsa`（关联主事件：TeaBot 与 Anatsa 官方商店多阶段 Dropper 绕过受限设置木马）· 体积 `11,883,034` 字节（`classes.dex` + `classes2.dex` 约 9.9 MB，无商业加壳）· SHA-256 `b45edcbdfe9ad1a1990d723dca4405014a4fa1c578b75799219a4298b16175de` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SessionDropper-Anatsa_b45edcbdfe9a_b45edcbdfe9ad1a1990d723dca4405014a4fa1c578b75799219a4298b16175de.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SessionDropper-Anatsa_b45edcbdfe9ad1a1.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：文件管理器工具伪装与多语种安全引导麻痹

* **行为序列与强迫交互**：
  1. 样本以多语种文件管理工具 `X-File Manager` 外观上架或分发，在第一阶段安装包中完全不声明 `BIND_ACCESSIBILITY_SERVICE` 权限，以降低冷启动与安装阶段的敏感权限告警风险。
  2. 应用启动后展示蓝色视觉风格的引导页与“安全文件夹 / 隐私加密”功能卖点，覆盖日语、越南语、韩语、英语等多语种界面，借文件加密保护与一站式管理话术引导用户点击 `Next` 推进后续授权流程。
* **真实诱骗原话 / 界面文案**：

> **【引导首屏与次屏界面文案】**
> * `"Protect files with strong encryption"`（用强加密保护文件）
> * `"Manage Files All in One"`（一站式管理所有文件）

![阶段 1 实景（本机实拍）：X-File Manager 引导首屏，展示绿色与橙色文件夹、钥匙及锁盾插画，中部文字“Protect files with strong encryption”与底部 Next 按钮](../../../../assets/samples/android/b45edcbdfe9a_emu_step1.png)

![阶段 1 实景（本机实拍）：X-File Manager 引导次屏，展示人物检索文件柜插画，中部文字“Manage Files All in One”与底部 Next 按钮](../../../../assets/samples/android/b45edcbdfe9a_emu_step2.png)

#### 阶段 2：全盘存储、包可见性侦察与未知应用安装授权诱导

* **行为序列与强迫交互**：
  1. 在“安全文件夹”与文件管理业务名义掩护下，应用在 `AndroidManifest.xml` 中共计申请 17 项权限，重点涵盖外部存储全盘管理（`MANAGE_EXTERNAL_STORAGE`）、全盘已安装应用侦察（`QUERY_ALL_PACKAGES`）、应用使用情况访问（`PACKAGE_USAGE_STATS`）以及安装未知应用权限（`REQUEST_INSTALL_PACKAGES`）。
  2. 通过组合包可见性侦察与安装请求权限，一阶段外壳具备探测设备内既有应用分布并引导开启应用内安装权限的基础能力。
* **真实诱骗原话 / 界面文案**：原有档案未记录本阶段具体弹窗文案（`classes.dex` 字符串核验仅命中 `'signin'` 字样，未见独立网页或弹窗登录框界面）。

#### 阶段 3：会话式二阶段安装投递能力（关联外部家族画像与本地静态边界）

* **行为序列与强迫交互**：
  1. 根据外源样本情报与静态 DEX 能力索引，该样本底层包含 `PackageInstaller.Session` 安装会话投放接口及 `dynamic_dex_loader` 动态代码加载能力，同时命中 `keyguard_pin_check`、`webview_js_interface` 与 `a11y_find_by_text`（`AccessibilityNodeInfo` 字符串）特征。
  2. 在外部 `SessionDropper-Anatsa` 家族攻击链描述中，此类一阶段工具马甲用于绕过系统限制并静默投递二阶段银行窃密载荷（注：二阶段银行木马载荷本身及完整诱导 UI 仅来自外部家族归因，未在当前单包本地静态字节中直接闭合）。
* **真实诱骗原话 / 界面文案**：当前单包静态与真机实采中未观测到二阶段银行诱导弹窗原话。

---

### 真实样本静态逆向与代码对抗特征

* **零无障碍声明与关键权限配置**：经本地磁盘 APK 字节核验，`AndroidManifest.xml`（`targetSdkVersion=32`）共声明 17 项权限，包含 `REQUEST_INSTALL_PACKAGES`、`QUERY_ALL_PACKAGES`、`PACKAGE_USAGE_STATS` 与 `MANAGE_EXTERNAL_STORAGE`，**不含** `BIND_ACCESSIBILITY_SERVICE` 或 `AccessibilityService` 服务绑定声明。
* **DEX 载荷与能力特征**：包内含 `classes.dex` 与 `classes2.dex`（合计约 9.9 MB），无加壳器命中（`packer_hits` 为空）；静态扫描命中 `package_installer_session`、`dynamic_dex_loader`、`keyguard_pin_check`、`webview_js_interface`、`a11y_find_by_text`（仅命中 `AccessibilityNodeInfo` 类名字符串）及 `'signin'` 字符串。
* **签名证书特征**：APK 内含签名块文件 `BNDLTOOL.RSA`；外源元数据记录其主题字段为 `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View`（离线字节核验未独立校验证书签发主体真实性）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本案为基于 MalwareBazaar 在野样本的本地静态字节核验与模拟器界面实采剖析）
* **真实下载样本**：
  * SHA-256：`b45edcbdfe9ad1a1990d723dca4405014a4fa1c578b75799219a4298b16175de`
  * 本地样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SessionDropper-Anatsa_b45edcbdfe9a_b45edcbdfe9ad1a1990d723dca4405014a4fa1c578b75799219a4298b16175de.zip`
  * 本地样本总库载荷路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SessionDropper-Anatsa_b45edcbdfe9ad1a1.apk`
  * 本地解包实体路径：[b45edcbdfe9ad1a1990d723dca4405014a4fa1c578b75799219a4298b16175de.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b45edcbdfe9ad1a1/b45edcbdfe9ad1a1990d723dca4405014a4fa1c578b75799219a4298b16175de.apk)
  * 本地加密归档包路径：[b45edcbdfe9ad1a1990d723dca4405014a4fa1c578b75799219a4298b16175de.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/b45edcbdfe9ad1a1990d723dca4405014a4fa1c578b75799219a4298b16175de.zip)
