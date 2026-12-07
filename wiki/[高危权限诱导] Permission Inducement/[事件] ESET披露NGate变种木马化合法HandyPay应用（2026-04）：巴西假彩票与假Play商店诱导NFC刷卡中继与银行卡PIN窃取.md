# [事件] ESET披露NGate变种木马化合法HandyPay应用（2026-04）：巴西假彩票与假Play商店诱导NFC刷卡中继与银行卡PIN窃取

- **追踪批次**：`Hop-160A`
- **涉及地区**：拉美（巴西）
- **披露/更新时间**：2026-04
- **§0 准入自检**：ESET 2026-04-21一手研究披露NGate家族新变种（自2025-11活跃于巴西）：弃用旧版NFCGate而直接木马化合法NFC应用HandyPay（日志遗留GenAI典型表情符），经假彩票站与仿冒Google Play“银行卡保护”页诱导侧载，通过App界面引导贴卡中继NFC数据并套取银行卡PIN（A2+NFC中继诱骗）。

## 1. 机制与诱骗面综述

依据ESET 2026年4月21日发布的《New NGate variant hides in a trojanized NFC payment app》报告：攻击者不再复用广受关注的NFCGate工具，而是将合法Android NFC中继应用`HandyPay`反编译并疑似借助生成式AI注入恶意代码（调试日志中残留典型AI生成的表情符号）。该行动自2025年11月起针对巴西用户，通过同域名托管的假巴西彩票站（仿冒Rio de Prêmios）与高仿真假Google Play“银行卡安全保护”下载页诱导侧载安装。应用启动后以“核验领奖银行卡/激活卡片防盗保护”为名，一步步引导受害者先输入银行卡PIN码，再将实体非接触支付卡紧贴手机背部NFC感应区，实时将卡片APDU中继至远端攻击者设备用于ATM无卡取现与POS盗刷。

## 2. 端侧四阶段交互链

1. 受害者访问假巴西彩票站或仿冒Google Play页面，按指引下载并侧载安装被木马化的`HandyPay`恶意APK → 2. 应用打开后伪装为官方领奖或“银行卡防护校验”向导，要求受害者输入银行卡交易PIN以“绑定防盗验证” → 3. 随后界面弹出直观动画提示“请将您的银行卡贴近手机背面NFC区域保持10秒完成安全芯片同步” → 4. 受害者贴卡瞬间，恶意代码将真实NFC卡片流量经C2实时中继给在ATM/POS机前待命的团伙成员，配合窃得的PIN直接完成线下提现盗刷

## 3. 核心要点提炼

> 木马化合法NFC应用（`HandyPay`）结合“假彩票/假护卡页输入PIN + 动画引导手机背贴实体银行卡”，构成当前全球增长最快的NFC中继线下变现诱骗范式。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应在侧载检测中对重打包且同时请求`NFC`与网络长连接的非官方支付应用直接告警；page-tagger与3B Agent需对任何第三方App中同时出现“输入银行卡PIN”与“将实体银行卡贴近手机背面NFC感应”的界面组合触发最高级别反诈阻断；系统侧可配合Android 18金融AID细粒度权限门禁收敛风险。

## 5. 一手验证来源

- [New NGate variant hides in a trojanized NFC payment app - ESET](https://www.eset.com/blog/en/research/new-ngate-variant-hides-in-a-trojanized-nfc-payment-app/)
