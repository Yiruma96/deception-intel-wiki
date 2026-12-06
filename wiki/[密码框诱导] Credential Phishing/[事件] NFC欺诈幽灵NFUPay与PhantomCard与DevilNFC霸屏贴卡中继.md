# [事件] NFC 欺诈幽灵（NFU Pay / PhantomCard）与 DevilNFC 霸屏贴卡中继木马

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2025–2026 · 中国大陆、巴西及欧洲（Android）
* **涉事软件与样本**：NFU Pay 同源生态——中国区定制版「NFC 欺诈幽灵」（应用名 `中际·2‧3` 含零宽字符、`NFU`、`T4`、`鲲鹏支付`、`鲲鹏NFC`、`云联`、`e认证`、`NfX-7`；包名 `nfc.share.nfcshare`、`com.nfupay666.rc`；MD5：`07a8dcccfc3c5496423923a0033dbe11` 等）与巴西版 `PhantomCard`（`Proteção Cartões`，包名 `com.nfupay.s145`、`com.rc888.baxi.English`）；欧洲本土化变种 `DevilNFC` 与 `NFCMultiPay`

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | • **国内线**：冒充直播平台客服谎称开通会员每月扣费 800 元，或冒充航空公司退改签/征信修复客服电话联系受害人；<br>• **海外线**：通过仿冒 Google Play 商店页分发伪装成「银行卡安全保护工具（`Proteção Cartões`）」或银行验证客户端的 APK。 | **【扣费恐吓 / 账户安全核验】**<br>「您开通了会员直播服务，不取消每月扣800元！」 |
| **2. 诱导进入/下载** | 诱导侧载仅声明 5 项极简权限（含 `android.permission.NFC`，不申请无障碍或短信等传统高敏权限以实现极低杀软检出率）的 APK，应用名常混入 Unicode 零宽字符（如 `中际·2‧3`）逃避黑名单匹配。 | — |
| **3. 端内强迫交互** | • **贴卡保持 + 密码框套取 PIN**：界面展示高仿银联/银行卡核验页，要求受害者开启手机 NFC 功能，将实体银行卡紧贴手机背部保持数分钟「验证冲正」，并弹出密码框强制输入银行卡交易 PIN 码；<br>• **Kiosk 霸屏锁死（DevilNFC）**：DevilNFC 利用 Android **Kiosk Mode（屏幕固定/霸屏模式）**将受害者强行锁死在伪造银行界面内，在中继交易完成前禁止按主页键或返回键退出。 | **【伪装官方冲正与卡片保护验证】**<br>诱导将实体银行卡贴近手机背部完成「卡片安全核验 / 解除自动扣费」并输入卡片密码。 |
| **4. 盗刷/收割** | 木马通过 NFC HCE 读取实体卡芯片数据，经 WebSocket（如 `www.zjshare[.]xyz`）毫秒级实时转发 APDU 指令至异地同伙持有的 POS 机或 ATM 旁 Root 手机（卡模拟端），结合窃取的卡片 PIN 码直接完成异地无卡大额刷卡或 ATM 取现。 | — |







### 实测在野样本逆向剖析（直接挂载）

| 家族 / 实测包名 | SHA-256 | 静态逆向提取的高危权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `PhantomCard` / `com.nfupay.s145` | `a78ab0c38fc9d71e...` | 巴西语 `Proteção Cartões` 伪装 + `nfc.share.nfcshare.service.EmulationService` + `NFC_PREFERRED_PAYMENT_INFO` + 零无障碍贴卡窃 PIN | [查看完整逆向](./samples/%5Bsample%5D%20PhantomCard_com.nfupay.s145_a78ab0c3.md) |

### 汇聚信源与样本
* [启明星辰 ADLab（安全内参）：警惕“NFC 欺诈幽灵”——针对中国区用户的 NFC 中继攻击及恶意软件深度分析 (2026-01-23)](https://www.secrss.com/articles/87289)
* [ThreatFabric: PhantomCard — New NFC-Driven Android Malware Emerging in Brazil (2025-08-14)](https://www.threatfabric.com/blogs/phantomcard-new-nfc-driven-android-malware-emerging-in-brazil)
* [Cleafy Labs: NFC Relay Goes Local — DevilNFC & NFCMultiPay Analysis (2026-05-18)](https://www.cleafy.com/cleafy-labs/nfc-relay-goes-local-how-ai-is-accelerating-a-new-wave-of-independent-malware-developers)
* [深圳反诈中心：新型“贴卡盗刷”骗局（`e认证`、`NfX-7`）瞄准老年人 (2025-06-10)](http://ga.sz.gov.cn/gkmlpt/content/12/12220/post_12220465.html?jump=true)
