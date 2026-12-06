# [事件] 印度 MR ROBOT、GhostBat 交通罚单与婚礼请柬侧载木马

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2026 · 印度（Android）
* **涉事软件与样本**：MR ROBOT MaaS（外层 `com.apkshield.installer.*`，SHA-256：`8b8e44431aff7fcf38f67ac30d4c63250e51117861635a8510ea1c897df49488`）、GhostBat RAT（假 `mParivahan.apk` / RTO E-Challan，SHA-256：`98991cd9557116b7942925d9c96378b224ad12e2746ac383752b261c31e02a1f`、`d3bfcb0fc5cb22a4ba033a38d0cf402bf82bbbc2ab6c8c781096edd0ccf1563`）、SpyMax（`Wedding Invitation.apk`）、FatBoyPanel（900+ 假银行/KYC 样本）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 诈骗代理通过 Telegram 机器人（如 `MRrobottttt070_bot`）一键生成约 36 类仿冒交通罚单（RTO Challan）、电子婚礼请柬（`Wedding Invitation.apk`）、Aadhaar KYC、电费催缴或 SBI 积分兑换链接，经 WhatsApp 与短信（Smishing）群发。 | **【违章罚单恐吓 / 熟人请柬诱饵】**<br>短信/短链包含 `Govt-Check-challan`、`Payfineonline08` 或电子婚礼邀请函提示，诱导点击查看详情。 |
| **2. 诱导进入/下载** | 外层安装包故意篡改 ZIP 加密/压缩标志位破坏反编译，安装后展示高仿 Google Play 更新界面诱导开启「允许安装未知来源应用」，解密释放二阶段随机包名载荷并隐藏桌面图标。 | **【伪装官方商店组件更新】**<br>弹出假 Google Play 更新框要求点击更新方可查看罚单或请柬。 |
| **3. 端内强迫交互** | • **本地 VPN 黑洞屏蔽防护**：MR ROBOT 启动 `ApkShieldVpnService` 建立本地 VPN 黑洞阻断安全连接，同时请求短信、通话与无障碍权限；SpyMax 婚礼请柬变种还诱导将自身设为「默认主屏幕（Home App）」驻留；<br>• **小额验证套取 UPI PIN**：GhostBat 与 MR ROBOT 展示 ₹1–₹10 卢比小额交通罚单核验页，强迫输入 Aadhaar/PAN、银行卡号及 **UPI 交易 PIN 码**。 | **【小额核验与拖延安抚话术】**<br>按钮显示「Pay now」，提交卡密与 PIN 后界面提示：<br>「You will receive email confirmation within 48 hours」 |
| **4. 盗刷/收割** | 木马通过高优先级广播拦截短信 OTP 回传至暴露的 Firebase RTDB 或 Telegram，并静默拨打 `*21*<号码>#` 开启无条件呼叫转移屏蔽银行风控回访电话；部分 GhostBat 与假信用卡变种还在后台通过 `ProcessBuilder` 静默运行 XMRig 挖矿。 | — |

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_RTOeChallan_2026Jan_4Perms_ZeroA11y_SDK35_392272ef|[sample] Android_RTOeChallan_2026Jan_4Perms_ZeroA11y_SDK35_392272ef（2026-01-03 印度交通罚单RTO eChallan极简4权限免无障碍实样：SDK 35仅4权限+伪Google证书+Session安装+VPN服务）]]（`sha256:392272ef515d` · 本地实样已落盘）
- [[samples/[sample] Android_WeddingInvitation_2026Nov_ZeroA11y_NanjingNPCert_ee178473|[sample] Android_WeddingInvitation_2026Nov_ZeroA11y_NanjingNPCert_ee178473（2026-11-17 印度婚礼请柬侧载木马WEDDING INVITATION：免无障碍39权限通话录音全盘存储+南京NP证书）]]（`sha256:ee1784739318` · 本地实样已落盘）

| 家族 / 实测包名 | SHA-256 | 深度逆向提取的诱骗话术、权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `NetshieldVPN` / `app.yeyvy.vmbf.wh65` | `3b55697f406c8e0c...` | A8 本地 `VpnService`（`TunnelService`）+ 印地语婚礼祝福 `Shubh Aarambh` 诱设默认桌面 + 假 Google Play 更新页 + `InMemoryDexClassLoader` | [查看完整逆向](./samples/%5Bsample%5D%20NetshieldVPN_app.yeyvy.vmbf.wh65_3b55697f.md) |

### 汇聚信源与样本
* [CloudSEK: Inside "MR ROBOT" — Anatomy of a MaaS Operation Targeting Indian Bank Customers (2026-10-28)](https://www.cloudsek.com/blog/inside-mr-robot-malware-as-a-service-targeting-indian-bank-customers)
* [Cyble: GhostBat RAT — Inside the Resurgence of RTO-Themed Android Malware (2025-10-14)](https://cyble.com/blog/ghostbat-rat-inside-the-resurgence-of-rto-themed-android-malware/)
* [McAfee Labs: Android Malware Targets Indian Banking Users to Steal Financial Info and Mine Crypto (2025-08-04)](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/android-malware-targets-indian-banking-users-to-steal-financial-info-and-mine-crypto/)
* [CERT-In / CSK: SpyMax Android Malware (`Wedding Invitation.apk`) Alert CIVA-2025-2216 (2025-06-25)](https://www.csk.gov.in/alerts/SpyMax_android_malware.html)
* [Zimperium: Mobile Indian Cyber Heist — FatBoyPanel and His Massive Data Breach (2025-02-04)](https://zimperium.com/blog/mobile-indian-cyber-heist-fatboypanel-and-his-massive-data-breach)
