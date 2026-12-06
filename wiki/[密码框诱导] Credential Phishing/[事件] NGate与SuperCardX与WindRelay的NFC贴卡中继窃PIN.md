# [事件] NGate / SuperCard X / WindRelay / RatOn 的 NFC 贴卡中继与 PIN 窃取

* **攻击类型**：密码框诱导（仿冒银行 PIN 输入框 + NFC 近场芯片 APDU 中继）
* **活跃时间与地区**：2024–2026 · 中国大陆、欧洲及巴西
* **涉事软件与样本**：**NGate**（2024 捷克 & 2026 巴西篡改版 HandyPay）、**SuperCard X**（中文背景 MaaS，基于开源 NFCGate 改造的极简权限 Reader 端）、**WindRelay + SpyNote**、**RatOn + NFSkate**；国内仿冒“账户安全助手”、“NFC 验证中心”

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 退税/异常交易电话社工引流** | 短信或电话冒充银行客服/退税通知，诱导下载极简权限安全校验 App 或篡改版 NFC 支付工具（避开无障碍等高危权限以绕过杀软） | **【安全防护核验 / 异常交易恐吓】**<br>「你名下银行卡存在异常交易」「将银行卡贴近手机背面，配合完成芯片验证」 |
| **2. 仿冒 WebView 骗取银行卡 PIN** | 在端内高仿银行界面先行收集银行卡号与取款 PIN；RatOn 变种先禁用生物识别迫使用户回退输入锁屏 PIN | — |
| **3. 引导实体卡贴背与毫秒级 APDU 中继** | 弹出贴卡引导动画，诱导将实体非接银行卡紧贴手机背面；后台通过 `IsoDep` 读取 EMV 芯片 APDU 数据经 C2 实时中继至境外攻击者模拟卡端，在 POS/ATM 瞬间无卡套现 | — |







### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_202607_NGate_NFCRelay_DropstabBrana_8Perm_ZeroA11y_945d7a6e|Android 2026-07 NGate NFC 贴卡中继木马 Dropstab brana（仅 8 权限零无障碍却内置 IsoDep APDU + 斯洛伐克/波兰双语卡片窃密实样）]]（`945d7a6eb3ef` · `Android` · 本地实样已落盘）
- [[samples/[sample] Android_SuperCard_CBRFCardProtect10Perm_f788b353|[sample] Android_SuperCard_CBRFCardProtect10Perm_f788b353（俄罗斯央行银行卡防护Защита Карт ЦБРФ 10权限零无障碍SuperCard X+ HCE中继木马）]]（`sha256:f788b3536222` · 本地实样已落盘）
- [[samples/[sample] Android_SuperCard_Gosuslugi8Perm_e95e642a|[sample] Android_SuperCard_Gosuslugi8Perm_e95e642a（俄罗斯国家级政务门户Госуслуги 8权限零无障碍SuperCard X+ HCE卡中继木马）]]（`sha256:e95e642a99f9` · 本地实样已落盘）
- [[samples/[sample] Android_SuperCard_RussianFNS_8Perm_0e2aee7b|[sample] Android_SuperCard_RussianFNS_8Perm_0e2aee7b（俄罗斯联邦税务局ФНС 8权限零无障碍SuperCard X+ HCE卡仿真中继木马）]]（`sha256:0e2aee7b6cf5` · 本地实样已落盘）
- [[samples/[sample] Android_NFCGate_TWINT_ID_6Perm_f787559d|[sample] Android_NFCGate_TWINT_ID_6Perm_f787559d（2026-12-04 瑞士TWINT ID 6权限零无障碍NFC中继盗刷APK：SDK 34+nfc_isodep_apdu+锁屏PIN检测）]]（`sha256:f787559d5640` · 本地实样已落盘）

| 家族 / 实测包名 | SHA-256 | 静态逆向提取的高危权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `NGate` / `com.ghostnfc.client.opop59405446` | `b17d030bee75c749...` | 零无障碍极简 3 权限 NFC 中继（`targetSdk=34`，Debug 签名）+ `IsoDep` 实时透传 EMV 芯片 APDU 与话术套取银行卡 PIN | [查看完整逆向](./samples/%5Bsample%5D%20NGate_com.ghostnfc.client.opop59405446_b17d030b.md) |
| `SuperCardX` / `io.dxpay.remotenfc.supercard11` | `2c6b914f9e274821...` | 高危权限: `CAMERA`, `FOREGROUND_SERVICE`, `NFC`, `REQUEST_INSTALL_PACKAGES` | [查看完整逆向](./samples/%5Bsample%5D%20SuperCardX_io.dxpay.remotenfc.supercard11_2c6b914f.md) |
| `com.nfc.relay.emitter` | `cccf8efb1cddbdf3...` | 高危权限: `FOREGROUND_SERVICE`, `NFC`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` | [查看完整逆向](./samples/%5Bsample%5D%20UnknownFamily_com.nfc.relay.emitter_cccf8efb.md) |
| `com.relay.emitter` | `a1d82d6d2c95286a...` | 高危权限: `FOREGROUND_SERVICE`, `NFC`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` | [查看完整逆向](./samples/%5Bsample%5D%20UnknownFamily_com.relay.emitter_a1d82d6d.md) |
| `com.relay.reader` | `896ceae836386104...` | 高危权限: `NFC` | [查看完整逆向](./samples/%5Bsample%5D%20UnknownFamily_com.relay.reader_896ceae8.md) |

### 汇聚信源与样本
* [ESET: NGate Android Malware Relays NFC Traffic (2024-08-22)](https://www.welivesecurity.com/en/eset-research/ngate-android-malware-relays-nfc-traffic-to-steal-cash/)
* [ESET: New NGate Variant in Trojanized NFC App (2026-04-21)](https://www.welivesecurity.com/en/eset-research/new-ngate-variant-hides-in-a-trojanized-nfc-payment-app/)
* [Cleafy: SuperCard X Chinese-Speaker MaaS (2025-04-18)](https://www.cleafy.com/cleafy-labs/supercardx-exposing-chinese-speaker-maas-for-nfc-relay-fraud-operation)
* [Group-IB: WindRelay NFC + SpyNote RAT Combo (2026-08-12)](https://www.group-ib.com/blog/windrelay-nfc-spynote-rat-combo-fraud/)
* [ThreatFabric: The Rise of RatOn (2025-09-09)](https://www.threatfabric.com/blogs/the-rise-of-raton-from-nfc-heists-to-remote-control-and-ats)
* [威胁猎人：2025上半年互联网黑灰产趋势 (2025-07-22)](https://www.threathunter.cn/research/2025-h1-black-grey-industry)
- [NGate (`com.ghostnfc.client.opop35272586` / `af56cbeb`) — 2026-10 冒充STJ司法机构Android 14纯NFC IsoDep中继实测逆向](samples/[sample]%20NGate_com.ghostnfc.client.opop35272586_af56cbeb.md)
- [SuperCard X+ (`com.rheyhrbhxjjdjeubdec.udbxhcard` / `9b4d0782`) — 2025-08 基于开源NFCGate改造的HCE双向卡模拟中继木马实测逆向](samples/[sample]%20SuperCardX_io.dxpay.remotenfc_9b4d0782.md)
- [[[sample] SuperCardX_GosuslugiNFC_54eac45f]] — 23.5 MB SDK 34 SuperCard X+ 实测样本，冒充俄罗斯官方电子政务验证应用 `'Гос Услуги Верификация клиента'`，全清单仅 **10 项权限且完全无无障碍服务**，内部直接夹带 `libnfcgate.so` 与开源 NFCGate 原始免责声明，借 HCE 卡模拟实时中继实体银行卡与诱骗 PIN 码。
- [[[sample] SuperCardX_CBReserveNFC_45bba768]] — 21.1 MB SDK 34 同家族变体，将外观切换为俄罗斯央行资产保护诱饵 `'ЦБРезерв+'`（包名 `com.lvzzgakt.schovlyz`，自签 `CN=QN, O=RW`），同样保持仅 10 项权限、零无障碍与 `libnfcgate.so` + `HostApduService` 标准化流水线结构。
- [[[sample] SuperCardX_SecCert8PermNFC_d85e9e8c]] — 比前序 10 权限版本更极致的 SDK 34 SuperCard X+ 变体（`'Сертификат Безопасности'` = 安全证书）：全清单仅 **8 项权限、既无无障碍也无通知监听**，仅凭 `HostApduService` + `libnfcgate.so` 即可完成实体卡 NFC 中继与钓鱼 PIN 收割。
- [[[sample] SuperCardX_MirPayCB8PermNFC_31fdaa61]] — SDK 34 极简 8 权限 SuperCard X+ 变体，直接冒充俄罗斯本土非接支付品牌 **`MirPayCB`**（`com.svzqkoiy.gygflxqn`），完美合理化“打开 NFC 并贴近银行卡”操作要求，配合 `libnfcgate.so` 实时转发 APDU 盗刷。
