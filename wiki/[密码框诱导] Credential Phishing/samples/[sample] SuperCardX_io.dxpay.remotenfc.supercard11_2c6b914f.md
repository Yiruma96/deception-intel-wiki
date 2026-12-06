---
sha256: 2c6b914f9e27482152f704d3baea6c8030da859c9f5807be4e615680f93563a0
family: "SuperCardX"
package: "io.dxpay.remotenfc.supercard11"
app_name: "Verifica Carta"
track: 密码框诱导
source: MalwareBazaar / Cleafy
first_seen: "2025-03-24"
analyzed_at: 2026-12-06
analysis_depth: deep_manual
ui_self_check: "受害者接到假冒银行反诈客服电话并侧载意大利语伪装应用「Verifica Carta（银行卡核验）」后，被应用界面与电话话术诱导取消免密限额、将实体芯片银行卡贴靠手机背面 NFC 感应区并输入 PIN 码，实则经 HostApduService 实时中继至远端盗刷 POS 机完成非接支付。"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2c6b914f9e274821\\2c6b914f9e27482152f704d3baea6c8030da859c9f5807be4e615680f93563a0.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\2c6b914f9e27482152f704d3baea6c8030da859c9f5807be4e615680f93563a0.zip"
sample_on_disk: true
---

# [深度样本剖析] SuperCard X / Verifica Carta（`io.dxpay.remotenfc.supercard11` · `2c6b914f9e27` & 2025-08 加固变体 `9b4d0782f275`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[2c6b914f9e27482152f704d3baea6c8030da859c9f5807be4e615680f93563a0.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2c6b914f9e274821/2c6b914f9e27482152f704d3baea6c8030da859c9f5807be4e615680f93563a0.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2c6b914f9e274821\2c6b914f9e27482152f704d3baea6c8030da859c9f5807be4e615680f93563a0.apk`)
> - 加密归档包：[2c6b914f9e27482152f704d3baea6c8030da859c9f5807be4e615680f93563a0.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2c6b914f9e27482152f704d3baea6c8030da859c9f5807be4e615680f93563a0.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2c6b914f9e27482152f704d3baea6c8030da859c9f5807be4e615680f93563a0.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：受害者被假银行风控客服以“核验卡片安全”为由诱导侧载名为 `Verifica Carta`（意语“验证银行卡”）的 `SuperCard X` 读卡端 APK，按界面指引将实体 EMV 银行卡贴在手机背面 NFC 区域并输入银行卡 PIN 码，卡片 APDU 响应被实时中继至攻击者控制的 POS 刷卡端手机完成异地闪付或 ATM 盗刷。

## 一、双代实测在野包横向对比（2025-03 初代 vs. 2025-08 360 加固变体）

| 维度 | 实测包 1（2025-03 意大利在野读卡端） | 实测包 2（2025-08 `SuperCard X+ 12.2.2`） |
| :--- | :--- | :--- |
| **SHA-256** | `2c6b914f9e27482152f704d3baea6c8030da859c9f5807be4e615680f93563a0` | `9b4d0782f27576f10babc6cab612be97f292afc0b08a9a67e93c4b727c169430` |
| **包名 / 显示名** | `io.dxpay.remotenfc.supercard11` / `Verifica Carta` | `com.rheyhrbhxjjdjeubdec.udbxhcard` / `SuperCard X+` |
| **SDK / 加固壳** | `minSdk=26` / `targetSdk=34`（明文无壳） | `minSdk=26` / `targetSdk=34`（**实测检出 `360Jiagu` 加固壳**） |
| **核心 NFC HCE 服务** | `io.dxpay.remotenfc.supercard.nfc.hce.ApduService` | `io.dxpay.remotenfc.xjoeewgomv.nfc.hce.ApduService`（保留 `io.dxpay.remotenfc` 基类） |
| **DEX 实测行为 API** | `nfc_host_apdu`、`nfc_isodep_apdu`、`a11y_find_by_text`、`device_admin_reset_pwd` | 同左，新增 `hce.xml` 显式支付 AID 声明 |

## 二、实测逐字诱骗话术与华语 MaaS 商业化铁证（提取自 `resources.arsc`）

通过对未加壳样本 `2c6b914f` 的 `strings.xml` 做多语种完整解包，直接提取出该黑产套件**面向意大利受害者的前端伪装文案**以及**面向黑产买家的中英双语 MaaS 商业说明原文**：

1. **面向黑产运营商的中英双语内置说明（`about_text` — 铁证级溯源原话）**：
   > **简体中文（`zh-rCN`）**：`"本软件是一个银行卡支付中继工具，分为 CARD（读卡端）和 POS（刷卡端）版 (此版为读卡端)。前者用来读取银行卡，后者用来在POS机上刷卡。我们通过Telegram和用户紧密联系，任何非来自我们 Telegram 官方频道的 Apk 下载均视为假冒，可能窃取您的私人信息或加密货币。另外，我们的APP内置USDT充值功能，请不要信任任何第三方充值渠道。注意: 请勿执行高风险交易，您需自行承担资金损失或其它法律风险。© 2024 dxPay Inc."`
   > **英文默认**：`"This software is a bank card payment relay tool, divided into Card Reader and POS Tapper versions (this one is Card Reader). The former is used to read the remote bank card, and the latter is used to pay the card on POS... © 2024 dxPay Inc."`
2. **面向受害者的界面伪装与状态提示原话（中/英/意混编）**：
   - 应用与读卡伪装名：`Verifica Carta` / `Verifica Carta-CR`（`zh-rCN`：`Verifica Carta 读卡端`）
   - 假更新提示：`apk_update_title`: `"Verifica Carta%1$s Updating…"` / `apk_update_description`: `"Downloading new version %1$s"`
   - 支付模式与卡片支持：`applepay_on`: `"Apple Pay Mode: Enabled"`（`苹果Pay兼容模式: 开启`）；`american_express_china_debit_and_credit_cards`: `"American Express (China debit and credit cards)"`；`atm_card`: `"ATM card"`
   - 风控拒登提示：`bad_device`: `"Your device is not in compliance with our policy. Please change a device."`
   - 内置 NFC 故障排查文档：`assets/html/desfire-info.en.html`（`"DESFire cards - Known Bugs — Android has a bug which interferes with DESFire cards, a popular card for payment systems. We have built a workaround..."`）。

## 三、HCE 支付 AID 实测剖析与端侧行为链

在 2025-08 变体 `9b4d0782` 的 `res/xml/hce.xml` 中直接提取出免锁屏非接支付仿真配置：
```xml
<host-apdu-service
    android:requireDeviceUnlock="false"
    android:apduServiceBanner="@7F080115">
  <aid-group android:category="payment">
    <aid-filter android:name="325041592E5359532E4444463031"/> <!-- 2PAY.SYS.DDF01 (EMV Contactless PPSE) -->
    <aid-filter android:name="315041592E5359532E44444630"/>   <!-- 1PAY.SYS.DDF01 -->
  </aid-group>
</host-apdu-service>
```
1. **短信/语音社工引导降额并侧载**：假银行客服以“异常刷卡/需取消消费限额并做卡片核验”为由，诱使受害者打开手机银行调高非接限额，再通过 WhatsApp 发送 `Verifica Carta` APK。
2. **极简界面零无障碍欺骗**：与传统银行木马不同，**本样本不申请无障碍权限、不弹出复杂覆盖层**，仅申请 `NFC` 权限并展示极简“卡片核验/贴卡读取”页，大幅降低受害者与传统杀软警觉。
3. **贴卡读芯片 + 话术套 PIN 实时中继**：诱导将实体卡紧贴手机背部，利用 `IsoDep` 读取 EMV 芯片 APDU 报文，经 mTLS 通道毫秒级转发给远端团伙的 POS 端（`HostApduService` `requireDeviceUnlock="false"` 注册 `2PAY.SYS.DDF01` 支付 AID），同时结合电话或假输入框骗取的银行卡 PIN 完成 ATM 取现或大额 POS 刷卡。

## 四、端侧检测智能体（SG / HSDR / page-tagger / 3B Agent）落地判据

- **破解“零无障碍”静默盲区（SG + HSDR）**：针对非官方钱包/非正规银行签名的侧载 APK，只要同时满足 **① 声明 `NFC` + `IsoDep` 或注册 `category="payment"` 的 `HostApduService`（`2PAY.SYS.DDF01`） + ② 页面出现“验证卡片 / Verifica Carta / 贴卡核验 / 输入 PIN”或存在实时 WebSocket/TCP 转发流量**，直接判定为高危 NFC 中继窃密，零误报拦截（合法刷公交/门禁卡工具不会在非官方银行包内要求贴银行卡并索要 PIN，也不会跨网转发 `2PAY.SYS.DDF01` EMV APDU）。
- **抗加固追踪**：2025-08 新变体已套用 `360Jiagu` 加固壳，但清单中的 `HostApduService`、`res/xml/hce.xml`（`2PAY.SYS.DDF01`）及运行期 `IsoDep` + `page-tagger` 界面文本不受加固影响，可稳定检出。
