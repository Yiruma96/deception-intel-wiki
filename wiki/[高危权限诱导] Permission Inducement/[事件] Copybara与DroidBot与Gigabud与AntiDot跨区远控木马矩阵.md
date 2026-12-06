# [事件] Copybara、DroidBot、Gigabud 与 AntiDot 跨区远控木马矩阵

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2026 · 欧洲（意/西）、土耳其、东南亚（泰/越）及全球（Android）
* **涉事软件与样本**：Copybara（Zimperium 2026 统计全球前三大活跃银行木马之一，MQTT 协议 59 项远控指令）、DroidBot（土耳其语双通道 MaaS）、Gigabud RAT / Gigabud.Loan（与 SpyNote 共享基础设施，覆盖 50+ 金融 App）、AntiDot（LARVA-398 三合一 MaaS，精确 SHA-256：`c62faa663c6989f63aa8bb821ee5aa293cb3a185c68ee9bf16058d36247c8e8b`、`9f4f6b2967f8fa1bfb0bee0b29443c7469a7ceef7d913f270b9a00f71b700f96` 等 12 个样本）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | • **Copybara**：主要通过语音钓鱼（Vishing）冒充银行客服电话指导受害者点击短信链接；<br>• **Gigabud**：架设 79+ 个仿冒航空公司（如埃塞俄比亚航空）、政府税务或低息贷款的钓鱼下载站。 | **【客服电话手把手诱导 / 航司与贷款诱饵】**<br>在通话中实时指导受害者下载所谓「银行安全验证 / 航空退改 / 贷款审批」官方客户端。 |
| **2. 诱导进入/下载** | • **授权码门控反沙箱（Gigabud）**：安装打开后，必须先输入诈骗分子在电话/聊天中口头告知的专属「授权登录码」才会激活恶意模块，自动化沙箱首次动态运行因无码而完全静默漏检；<br>• **AntiDot 三合一打包**：自带专属 Loader 与加壳器绕过安装前扫描。 | — |
| **3. 端内强迫交互** | 激活后全屏阻断正常使用，持续弹出引导页面强迫开启系统「无障碍服务」与录屏权限（`MediaProjection`）；Copybara 在后台同步从 C2 拉取高仿目标银行与加密货币交易所品牌 Logo 的定制钓鱼页面。 | — |
| **4. 盗刷/收割** | • **录屏替代覆盖层（Gigabud / AntiDot）**：Gigabud 放弃易被检测的 HTML 覆盖层，改用无障碍+实时录屏直接偷窥受害者输入的网银密码与交易 PIN；<br>• **勒索化升级趋势（Zimperium 2026 年报）**：部分 2026 活跃银行木马在完成账户盗刷后，进一步加密手机本地文件勒索比特币，实现「盗刷 + 勒索」双重变现。 | — |

### 汇聚信源与样本
* [Zimperium: 2026 Mobile Banking Heist Report (34 Families Across 90 Countries) (2026)](https://lp.zimperium.com/hubfs/MAPS/REPORT/FIN/2026%20Mobile%20Banking%20%20Report.pdf)
* [Cleafy Labs: On-Device Fraud on the Rise — Exposing a Recent Copybara Fraud Campaign (2024-03-04)](https://www.cleafy.com/cleafy-labs/on-device-fraud-on-the-rise-exposing-a-recent-copybara-fraud-campaign)
* [Zscaler ThreatLabz: Technical Analysis of Copybara (59 MQTT Commands) (2024-08-21)](https://www.zscaler.com/tw/blogs/security-research/technical-analysis-copybara)
* [Cleafy Labs: DroidBot — Insights from a New Turkish MaaS Fraud Operation (2024-12-04)](https://www.cleafy.com/cleafy-labs/droidbot-insights-from-a-new-turkish-maas-fraud-operation)
* [Zimperium: Coordinated Gigabud & SpyNote Campaign Targeting 50+ Banking Apps (2024-09-12)](https://zimperium.com/resources/zimperium-identifies-coordinated-mobile-malware-campaign-targeting-banking-apps-worldwide)
* [PRODAFT GitHub IOC: AntiDot Android 3-in-1 MaaS Botnet Analysis & 12 SHA-256 Hashes](https://github.com/prodaft/malware-ioc/blob/master/AntiDot/README.md)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_Copybara_2026StarPatcherDualLang_5fc08b4c|[sample] Android_Copybara_2026StarPatcherDualLang_5fc08b4c（2026 Copybara Star Patcher跨语种变脸HTML：意语伪装Chrome更新、英语伪装Shizuku集成）]]（`sha256:5fc08b4c4197` · 本地APK与审计目录已落盘）
