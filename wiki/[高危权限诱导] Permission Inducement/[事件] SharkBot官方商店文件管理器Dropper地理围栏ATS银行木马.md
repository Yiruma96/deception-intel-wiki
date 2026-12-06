# [事件] SharkBot 官方商店文件管理器 Dropper 与地理围栏 ATS 银行木马

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2022–2025 · 英国（80.6%）、意大利（16.2%）、德国、西班牙、美国、澳大利亚、波兰（主动排除中/印/俄/乌等国）
* **涉事软件与样本**：`SharkBot` Dropper（`Codice Fiscale 2022` `com.iatalytaxcode.app` `5649fb11661e059a6fa276127be2ea688471fec7cd3b1f4b2745a7d2b048cc26`、`File Manager Small, Lite` `com.paskevicss752.usurf` `84cad5780bb72075a9904040811e82fae39243d0a28c51f6095bc8b841c55356`）及载荷 `_File Manager`（`9a8345bcbc06fc4225d7b03d0a8a4c04c3e7b2fafbf9e00e7ca57dd95034ae34`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 伪装成文件管理器或杀毒清理工具上架 Google Play，利用工具属性合理化申请 `REQUEST_INSTALL_PACKAGES` 安装权限；运行后严格校验 SIM 卡归属地（仅 `GB`/`IT` 等目标国激活）及是否装有目标银行 App。 | **【伪装文件管理与杀毒更新】**<br>（一手报告未披露弹窗逐字原话） |
| **2. 诱导进入/下载** | 命中目标国银行环境后从远端下载完整 `SharkBot` APK，弹出假冒「应用更新」对话框诱导用户手动确认安装。 | — |
| **3. 端内强迫交互** | 载荷强迫请求无障碍服务，获权后自动点击授予短信读取与悬浮窗权限，通过 DGA 域名生成算法连回 C2；在银行 App 上弹出仿冒登录覆盖层窃取凭据。 | — |
| **4. 盗刷/收割** | 驱动低交互自动化转账系统（ATS）在正版银行 App 内自动填写收款单并拦截短信/通知栏 OTP，无需人工全程值守即完成盗转。 | — |

### 汇聚信源与样本
* [Bitdefender Labs: Android SharkBot Droppers on Google Play Underline Platform's Security Needs](https://www.bitdefender.com/en-us/blog/labs/android-sharkbot-droppers-on-google-play-underlines-platforms-security-needs)
* [ThreatFabric: Malware Wars — The Attack of the Droppers](https://www.threatfabric.com/blogs/the-attack-of-the-droppers)

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] SharkBot_FileVoyagerDropper_900fe34d]] — 与 `X-File Manager` 高度同源的另一款批量换壳 SharkBot 文件管理器释放器 `FileVoyager`（`com.potsepko9.FileManagerApp`，SDK 32，17 权限零无障碍），实证黑产通过更换个人开发者包名批量向官方商店铺货同构 Dropper。
