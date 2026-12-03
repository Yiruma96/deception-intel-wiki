# [事件] 虚拟摄像头即服务（LordVCAM、FakeTools、Tianqiong 与 ProKYC）击穿生物识别 eKYC

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2026 · 中国大陆及全球（iOS / Android / WebRTC / 桌面端）
* **涉事软件与样本**：`LordVCAM 3.0.47` / “三色相机”（`com.apple.avservicesd.roothide` / `lordvcamroothide.dylib`）、`FakeTools` / “虚拟工具箱 5.5”（`com.xuuz.faketools`）、`Tianqiong v1.3.2`（`com.tianqiong.thadmin` 零恶意特征 WebRTC SaaS）、`ProKYC` 桌面端深伪注入套件

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | • **受害者人像物料获取**：黑产通过前期钓鱼 App（如仿冒政务/退税/贷款实名核验）或地下数据渠道获取受害者静态身份证正反面与大头照，批量合成逾 5 万条「摇头、眨眼、张嘴」动态视频；<br>• **双向视频客服欺骗（Tianqiong）**：诈骗团伙租用零恶意代码的 `Tianqiong` WebRTC 客户端伪装官方视频核验坐席联系受害人。 | **【前置动作活体诱采提示】**<br>涉诈核验页高频指令：「请眨眼」「请张嘴」「向左/右转头」 |
| **2. 采集管线底层注入** | 彻底绕过传统对手机屏幕翻拍的呈现攻击检测（PAD，iProov 统计 iOS 注入攻击激增 1,151%）：<br>• **iOS 守护进程共享内存注入（LordVCAM）**：下沉至系统相机守护进程 `mediaserverd` 与 `avfsupportd`，将合成视频流零拷贝写入 `IOSurface` 共享内存；<br>• **Android / WebRTC 轨道替换（Tianqiong）**：无须 Root，服务端下发 `virtualCam: true` 解锁界面「虚拟画面」按钮，通过 `UriVideoCapturer` 或 `canvas.captureStream(30)` 将假客服循环视频注入通话轨道并叠加真人实时诈骗语音。 | — |
| **3. 实时炫彩打光与传感器伪造对抗** | 当银行、交易所或政务（如学信网）eKYC 发起**屏幕炫彩打光活体 + 动作指令 + 数字朗读**复合校验时，`LordVCAM` 调用内置着色器在人脸椭圆区域实时模拟对应颜色屏幕反光，并同步伪造陀螺仪姿态抖动与麦克风音频桥接；`ProKYC` 则将静态证件照实时驱动为响应动作指令的视频流。 | — |
| **4. 盗刷/收割** | 黑产在自持设备上直接击穿手机银行大额转账刷脸风控、异地盗开加密货币交易所账户或冒名篡改关键政务学籍/信贷绑定信息。 | — |

### 汇聚信源与样本
* [威胁猎人：《失守的采集层：虚拟摄像头即服务如何击穿生物识别 eKYC 与视频核验》(2026-11-28)](https://www.threathunter.cn/research/2026-virtual-camera-as-a-service-ekyc)
* [威胁猎人：《2025 年全球 KYC 攻击风险研究报告》(2026-02-05)](https://www.threathunter.cn/research/2025-global-kyc-attack-risk-report)
* [Cato Networks: ProKYC — Selling Deepfake Tool for Account Fraud Attacks (2024-10-09)](https://www.catonetworks.com/blog/prokyc-selling-deepfake-tool-for-account-fraud-attacks/)
* [iProov: Industrialized AI Deception Drives 1,151% Surge in iOS Injection Attacks (2026-04-08)](https://www.iproov.com/press/iproov-issues-annual-threat-intelligence-report)
* [Persona: Device-Based Biometric Injection Attacks Report (2026-11-24)](https://withpersona.com/guides/injection-attack-report-2026/)
* [北京日报：警方查获 5 万多条合成“摇摇头”“眨眨眼”动态人脸视频黑产链 (2026-03-16)](https://xinwen.bjd.com.cn/content/s69b7a659e4b0687a28929de4.html)
