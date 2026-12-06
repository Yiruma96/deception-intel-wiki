# [事件] GoldPickaxe、GoldKefu 与 Taotie（GoldFactory 团伙）刷脸活体诱采木马

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2026 · 泰国、越南、印度尼西亚等东南亚地区及跨洲外溢（iOS / Android）
* **涉事软件与样本**：GoldFactory 团伙旗下 `GoldPickaxe.iOS`（`4571f8c8560a8a66a90763d7236f55273750cf8dd8f4fdf443b5a07d7a93a3df`）、`GoldPickaxe.Android`（2024 版 `b72d9a6bd2c350f47c06dfa443ff7baa59eed090ead34bd553c0298ad6631875`；2026-07 仿冒“快播 KuaiBo”靶向 118 款印尼金融 App 变种 `06bcd82d0334b7c420cad04bc543808b7e54ba32ca53d527a711bbc64c17403a` 等 20 个样本）、`GoldDiggerPlus/GoldKefu`（`b5dd9b71d2a359450d590bcd924ff3e52eb51916635f7731331ab7218b69f3b9`）、2026 印尼税务 `Coretax` 同源新分支 `Taotie（饕餮）`

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 诈骗团伙冒充泰国数字养老金（`Digital Pension`）、印尼国家税务局（`Coretax`）客服，通过 LINE / WhatsApp 发送钓鱼链接，或以成人流媒体（仿冒“快播 KuaiBo”）落地页吸引下载。 | **【伪装官方税务养老金 / 异常转账恐吓】**<br>「3 million Thai baht has been transferred...」 |
| **2. 诱导进入/下载** | • **iOS 侧载链**：从早期滥用苹果 TestFlight 升级为诱导安装恶意 **MDM 移动设备管理描述文件**接管设备；<br>• **Android 侧载链**：利用系统 `SessionInstaller` 两阶段释放加密载荷以绕过 Android 13+ 受限设置。 | — |
| **3. 端内强迫交互（降级锁屏 + 故意失败重录活体）** | • **强制关闭原生刷脸套取 PIN**：2026 变种下发 `disable_face_true` 指令禁用手机原生人脸解锁，强迫受害人回退至伪造锁屏页输入数字 PIN 或手势密码；<br>• **全套动作活体诱采与故意报错重录**：弹出高仿政府/银行实名认证页，依次指示完成眨眼、微笑、左右转头、点头与张嘴，并下发 `face_video_judu` **故意反复弹出识别失败提示**，诱骗受害人在不同光线角度多次重录超清面部视频。 | **【交互式活体动作指令与故意报错话术】**<br>「Please hold the camera steady」<br>「Please blink」<br>故意报错重录提示：「Face recognition failed」<br>黑屏遮罩文案：「System Update」 |
| **4. 盗刷/收割** | 攻击团伙将采集到的多角度高清人脸视频与证件照输入 AI Deepfake 换脸引擎，在攻击者自持的安卓真机上通过摄像头注入登录目标银行 App，直接绕过活体刷脸大额转账风控盗空存款。 | — |







### 实测在野样本逆向剖析（直接挂载）

| 家族 / 实测包名 | SHA-256 | 静态逆向提取的高危权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `GoldDigger` / `com.aa.bb` | `bba9bc21a322ea0e...` | 高危权限: `BIND_ACCESSIBILITY_SERVICE`, `CALL_PHONE`, `CAMERA`, `FOREGROUND_SERVICE`, `QUERY_ALL_PACKAGES` | [查看完整逆向](./samples/%5Bsample%5D%20GoldDigger_com.aa.bb_bba9bc21.md) |

| `GoldPickaxe` / `com.lsewzhl.evzhtsy` | `b72d9a6bd2c39e14...` | 伪装泰国官方 `Digital Pension` + 抄袭会计总署泰语政务长文掩护 `com.ojbk.mookno.service.HelpService` 无障碍与刷脸活体采集 | [查看完整逆向](./samples/%5Bsample%5D%20GoldPickaxe_com.lsewzhl.evzhtsy_b72d9a6b.md) |
### 汇聚信源与样本
* [Group-IB: GoldFactory — First iOS Trojan Collecting Facial Recognition Data (2024-02-15)](https://www.group-ib.com/blog/goldfactory-ios-trojan/)
* [Group-IB: Beyond Tax Returns — Shared GoldFactory Infrastructure & Taotie in Indonesia Coretax (2026-02-19)](https://www.group-ib.com/blog/indonesia-tax-impersonation-goldfactory-malware/)
* [Zimperium zLabs: GoldPickaxe Returns — Biometric Information as Important as Money (2026-07-09)](https://zimperium.com/blog/goldpickaxe-returns-when-your-biometric-information-is-as-important-as-your-money)
* [Zimperium GitHub IOC: 2026-07-GoldPickaxe APK Hashes & C2 Commands](https://github.com/Zimperium/IOC/tree/master/2026-07-GoldPickaxe)
