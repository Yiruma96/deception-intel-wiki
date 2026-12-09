# [sample] Android 16（SDK 36）乌兹别克婚礼照 `To'ydan arxivi (8).jpeg` 一阶段投放器实样（`com.yo.iron` / `6929dc1f`）

* **攻击类型**：高危权限诱导 · Android 假相册文件名社工诱饵、两阶段零无障碍会话投放器（Stage-1 Dropper）与 AOSP 测试密钥混签伪装
* **活跃时间与地区**：2026-12-06（MalwareBazaar 实时捕获 `Toydan_arxivi_8_EVANGELION_Dropper_6929dc1f530b.apk`）· 面向乌兹别克语及俄语区用户（适配 Android 16）· 样本大小 `1,084,644` 字节
* **涉事软件与样本**：
  * **伪装应用与包名**：`To'ydan arxivi (8).jpeg`（乌兹别克语“婚礼档案 (8).jpeg”，包名 `com.yo.iron`，`targetSdk=36`，`minSdk=26`，`Launchers=2`）
  * **签名证书**：`META-INF/PLATFORM.RSA`；上游逆向记录显示其采用公开泄露的 AOSP 测试密钥主体 `Email Address: android@android.com, CN=Android, OU=Android, O=Android, L=Mountain View, ST=California, C=US`（有效期 `2008-04-15` 至 `2035-09-01`，SHA-256 指纹 `C8 A2 E9 BC CF 59 7C 2F B6 DC 66 BE E2 93 FC 13 F2 FC 47 EC 77 BC 6B 2B 0D 52 C1 1F 51 19 2A B8`）
  * **恶意家族**：`Evangelion-Dropper-Uzbek`（MalwareBazaar 标签 `apk, banker, dropper, EVANGELION, signed, stealer`；与同日 `Tօ ’ ʏdan arxivi(10).jpeg` `a96be0f7` 属同家族动态变种）
  * **高危组件与权限**：`AndroidManifest.xml` 实测声明 16 项权限（原始摘要曾记作 17 项），含 `REQUEST_INSTALL_PACKAGES` 与 `BIND_VPN_SERVICE`（`VpnService=1`），无任何 `BIND_ACCESSIBILITY_SERVICE` 或无障碍服务声明（`Accessibility=0`）；DEX 命中 `package_installer_session` 与 `vpn_service_prepare`
  * **混淆与密文特征**：ARSC 中的 `update_license_body`（默认语系与 `uz` 乌兹别克语系）采用独立随机前缀 `#l88Y7*5r6#` 加密
  * **SHA-256**：`6929dc1f530b29ea545109a2da0a4692766819c2c91db2961a06d2e12921d91a`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Evangelion-Dropper-Uzbek_6929dc1f530b_6929dc1f530b29ea545109a2da0a4692766819c2c91db2961a06d2e12921d91a.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Evangelion-Dropper-Uzbek_6929dc1f530b29ea.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：婚礼照片压缩包社工投递与零无障碍落地

* **行为序列与强迫交互**：
  1. 攻击者利用 `To'ydan arxivi (8).jpeg`（婚礼相册照片压缩包）主题进行社工投递，诱骗受害者下载侧载该 APK。
  2. 样本面向 Android 16（`targetSdk=36`）构建并保持 16 项极简清单权限与零无障碍服务声明（无 `BIND_ACCESSIBILITY_SERVICE`），从而在初装阶段避免触发系统的受限设置拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段对话原话，仅利用文件名 `To'ydan arxivi (8).jpeg`（乌兹别克语“婚礼档案 (8).jpeg”）实施诱骗伪装。

#### 阶段 2：运行期解密假许可协议弹窗并诱导放行未知来源安装

* **行为序列与强迫交互**：
  1. 应用运行后在内存解密以 `#l88Y7*5r6#` 前缀存储的 `update_license_body` 长篇俄语/乌兹别克语假许可协议更新正文，诱导受害者点击同意并触发更新安装流程。
  2. 当系统弹出未知来源应用安装限制提示时，引导用户在系统 `Install unknown apps` 设置页面勾选 `Allow from this source` 开关，并确认安装释放包。
* **真实诱骗原话 / 界面文案**：原文未披露解密后的俄语/乌兹别克语假许可协议明文（静态资源中以 `#l88Y7*5r6#` 前缀密文形式存放于 `update_license_body` 键下）。

![阶段 2 实景（同机制系统界面参照）：前 4 帧展示 Android 系统拦截未知来源安装后诱导跳转「Install unknown apps」开启「Allow from this source」开关并弹出「Do you want to install this application?」确认安装页的完整流程](../../../../assets/samples/android/545fb5d571ca_utg_storyboard.png)

#### 阶段 3：调用 PackageInstaller$Session 释放二阶段木马与 VPN 绑定

* **行为序列与强迫交互**：
  1. 借由清单中的 `REQUEST_INSTALL_PACKAGES` 权限与 `PackageInstaller$Session` 机制释放并部署二阶段监听木马主体。
  2. 同时声明 `BIND_VPN_SERVICE`（`vpn_service_prepare`）与双入口启动器配置（`Launchers=2`），为后续流量绑定与桌面图标切换提供支撑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **单 DEX 静态结构与权限边界**：
  * APK 共含 123 个条目，仅含 1 个 `classes.dex`（`1,188,608` 字节），无 `.so` 原生库、无商用加壳特征、静态 URL 提取为空。
  * `AndroidManifest.xml` 实测声明 16 项权限，关键权限包括 `REQUEST_INSTALL_PACKAGES` 与 `BIND_VPN_SERVICE`，无任何无障碍权限或无障碍服务声明；DEX 文本命中含 `password`/`login`/`credential`/`cvv` 等字符串字面量，但静态层面无 UI 级假密码框证据。
* **超长多语言密文 ARSC 规避静态文案检测**：
  * 上游逆向分析记录样本在 `update_license_body` 中为默认语系与 `uz` 语系分别内置长达数 KB 的 `#l88Y7*5r6#` 前缀加密密文；结合同家族另一变种 `a96be0f7`（使用 `=d2bm+jw=` 前缀），证明该投放器构建器在每次编译时动态轮换 ARSC 加密前缀（注：纯静态字节字段解析无法直接证实密文明文内容）。
* **平台签名文件与 AOSP 测试密钥记录**：
  * 签名文件为 `META-INF/PLATFORM.RSA`，上游逆向记录指认其证书主体为公开泄露的 AOSP 测试密钥（`CN=Android, E=android@android.com`，指纹 `C8 A2 E9 BC ... 19 2A B8`，有效期 `2008-04-15` 至 `2035-09-01`）；需注意仅凭静态文件名 `PLATFORM.RSA` 本身并不足以单独等同于测试密钥定性。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本篇基于 MalwareBazaar 实时捕获单包实样逆向分析；关联统计事件档案见同目录 `[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证.md`）
* **真实下载样本**：
  * SHA-256：`6929dc1f530b29ea545109a2da0a4692766819c2c91db2961a06d2e12921d91a`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Evangelion-Dropper-Uzbek_6929dc1f530b_6929dc1f530b29ea545109a2da0a4692766819c2c91db2961a06d2e12921d91a.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Evangelion-Dropper-Uzbek_6929dc1f530b29ea.apk`
