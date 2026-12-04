# [事件] Chameleon 强制中断指纹/人脸生物识别降级回 PIN 窃取锁屏密码木马

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2023–2024 · 澳大利亚、波兰、英国、意大利与加拿大（冒充 Chrome 及餐饮企业 CRM）
* **涉事软件与样本**：`Chameleon`（伪装 `Google Chrome` `Z72645c414ce232f45.Z35aad4dde2ff09b48` `2211c48a4ace970e0a9b3da75ac246bd9abaaaf4f0806ec32401589856ea2434`、`com.busy.lady` `0a6ffd4163cd96d7d262be5ae7fa5cfc3affbea822d122c0803379d78431e5f6`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 经钓鱼页与 `Zombinder`（基于 PackageInstaller SESSION_API）伪装成 Chrome 或企业 CRM 工具投放主载荷。 | **【Android 13 受限设置分步 HTML 指引页】**<br>（一手报告未以纯文本披露逐字原话） |
| **2. 诱导进入/下载** | 检测 Android 13+ 受限设置状态后，自动渲染定制 HTML 图文教程一步步引导用户手动放行受限设置并启用无障碍服务。 | — |
| **3. 端内强迫交互** | 收到 `interrupt_biometric` 指令后持续监控 Keyguard，每当用户尝试刷脸或按指纹解锁时，**利用无障碍事件主动中断生物识别验证，强迫手机回退至传统 PIN/密码/图案输入界面**并瞬间截取明文锁屏密码。 | — |
| **4. 盗刷/收割** | 夜间利用窃取的 PIN 自动解锁手机并经无障碍代理完成端侧银行盗刷（DTO）。 | — |

### 汇聚信源与样本
* [ThreatFabric: Android Banking Trojan Chameleon Can Now Bypass Any Biometric Authentication](https://www.threatfabric.com/blogs/android-banking-trojan-chameleon-is-back-in-action)
* [ThreatFabric: Chameleon Is Now Targeting Employees Masquerading as a CRM App (2024-08)](https://www.threatfabric.com/blogs/chameleon-is-now-targeting-employees-masquerading-as-crm-app)
