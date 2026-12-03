# [事件] 中东阿联酋 ProSpy、ToSpy 仿冒通讯插件、迪拜警方假罚单与非洲 ArcticRAT USSD 劫持

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2026 · 阿联酋（UAE）、摩洛哥、尼日利亚、肯尼亚等中东与非洲地区（Android）
* **涉事软件与样本**：ToSpy（仿冒 `ToTok Pro` `ae.totok.chat.apk`，SHA-256：`e18683bc061e888f158c9a3a7478615df2d7daae1952a072d7f549cd1c1e326a`）、ProSpy（仿冒 `Signal Encryption Plugin`）、迪拜警方交通罚单与 `UAE PASS` 钓鱼套件、ArcticRAT（`net.iceflow.arcticlink` AI 短信提纯 + 运营商 USSD 远控）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | • **中东政警与加密通讯线**：冒充迪拜警察局（Dubai Police）发送交通违章立案短信与电话通知，或针对注重隐私的用户搭建高仿三星 Galaxy Store 与加密插件下载站推广 `Signal Encryption Plugin` / `ToTok Pro`；<br>• **非洲移动钱包与借贷线**：堆砌西非/东非本地移动支付品牌词（`Orange`、`MTN`、`Wave`）诱导安装借贷或金融助手 APK。 | **【假冒迪拜警方立案侦查通知】**<br>「You can check your mobile inbox, and our department at Dubai police will send you the investigation file number. Hope you have already received it from Dubai police.」 |
| **2. 诱导进入/下载** | 引导阿联酋受害人进入伪造的政府统一数字身份 `UAE PASS` 核验页，或手动侧载仿冒通讯加密增强插件 APK；安装获权后，ToSpy / ProSpy 自动跳转打开正版通讯软件并将自身桌面图标伪装成系统 `Play Services`。 | — |
| **3. 端内强迫交互** | 诱导开启无障碍、短信、电话及存储权限；在 `UAE PASS` 钓鱼场景中强迫输入阿联酋身份证号、银行卡号与一次性动态口令。 | — |
| **4. 盗刷/收割** | • **中东窃密与投屏盗刷**：后台持续窃取 `.ttkmbackup` 聊天备份与银行验证码，或配合阿联酋在野活跃的 `TZRat` 通过 ADB `scrcpy` 无图标静默投屏接管网银；<br>• **非洲运营商 USSD 静默划款（ArcticRAT / Hook v3）**：针对依赖无网 USSD 指令转账的非洲移动货币生态，ArcticRAT 调用 `call_snd` 在黑屏遮罩下直接静默执行运营商 USSD 转账与业务变更代码，并用大模型从海量短信中自动提纯高价值金融凭据。 | — |

### 汇聚信源与样本
* [ESET Research: New Spyware Campaigns (ProSpy & ToSpy) Target Privacy-Conscious Android Users in the UAE (2025-10-02)](https://www.eset.com/blog/en/research/new-spyware-campaigns-target-privacy-conscious-android-users-uae/)
* [Resecurity: Cybercriminals Impersonate Dubai Police & UAE PASS to Defraud Consumers (2024-12-11)](https://www.resecurity.com/blog/article/cybercriminals-impersonate-dubai-police-to-defraud-consumers-in-the-uae-smishing-triad-in-action)
* [ESET Research: Silent Takeover — TZRat Secretly Streams Screens in UAE & Romania (2026-12-01)](https://www.eset.com/blog/en/research/silent-takeover-new-android-malware-secretly-streams-screens/)
* [Zimperium: Uncovering ArcticRAT — AI-Powered Android RAT with Carrier USSD Execution (2026-11-12)](https://zimperium.com/blog/arcticrat-ai-powered-android-rat)
* [Zimperium: Mobile Banking Fraud 2026 in Europe, Middle East & Africa (2026-08-25)](https://zimperium.com/blog/mobile-banking-fraud-2026-malware-is-actively-targeting-mobile-banking-apps-in-europe-middle-east-africa)
