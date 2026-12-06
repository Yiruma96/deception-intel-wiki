---
sha256: a78ab0c38fc97406727e48f0eb5a803b1edb9da4a39e613f013b3c5b4736262f
family: "PhantomCard"
package: "com.nfupay.s145"
app_name: "Proteção Cartões"
track: 密码框诱导
source: MalwareBazaar / ThreatFabric
first_seen: "2025-07"
analyzed_at: 2026-12-06
analysis_depth: deep_manual
ui_self_check: "受害者安装伪装为巴西银行卡防盗工具「Proteção Cartões（卡片保护）」的 PhantomCard APK 后，在假卡片安全检测页被诱导输入银行卡密码并将实体卡贴靠手机背面 NFC 感应区，实则通过 EmulationService/IsoDep 将芯片数据实时中继盗刷。"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a78ab0c38fc97406\\a78ab0c38fc97406727e48f0eb5a803b1edb9da4a39e613f013b3c5b4736262f.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\a78ab0c38fc97406727e48f0eb5a803b1edb9da4a39e613f013b3c5b4736262f.zip"
sample_on_disk: true
---

# [深度样本剖析] PhantomCard / Proteção Cartões（`com.nfupay.s145` · `a78ab0c38fc9` · 巴西语“卡片保护”伪装与 `nfc.share` 商业中继框架实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[a78ab0c38fc97406727e48f0eb5a803b1edb9da4a39e613f013b3c5b4736262f.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a78ab0c38fc97406/a78ab0c38fc97406727e48f0eb5a803b1edb9da4a39e613f013b3c5b4736262f.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a78ab0c38fc97406\a78ab0c38fc97406727e48f0eb5a803b1edb9da4a39e613f013b3c5b4736262f.apk`)
> - 加密归档包：[a78ab0c38fc97406727e48f0eb5a803b1edb9da4a39e613f013b3c5b4736262f.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a78ab0c38fc97406727e48f0eb5a803b1edb9da4a39e613f013b3c5b4736262f.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a78ab0c38fc97406727e48f0eb5a803b1edb9da4a39e613f013b3c5b4736262f.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：面向巴西及葡语区受害者，`PhantomCard` 将基于开源/灰产 `nfc.share` 框架改造的 NFC 中继木马伪装为“银行卡安全保护工具” **`Proteção Cartões`**（`com.nfupay.s145`），在零无障碍权限下诱导用户输入银行卡 PIN 并将实体卡紧贴手机背部完成所谓“卡片芯片加密保护”，实则借 `IsoDep` 与 `HostApduService` 完成实时异地盗刷。

## 一、基础身份与 `nfc.share` 架构特征

- **SHA-256（前 12 位实测索引）**：`a78ab0c38fc9`（对应本机离线原包 `a78ab0c3...zip`）
- **包名 / 显示名**：`com.nfupay.s145`（归属 `NFUPay` 地下分发包名序列）/ **`Proteção Cartões`**（葡语：“银行卡保护”，`minSdk=25` / `targetSdk=33`）
- **伪造随机自签证书**：`CN=FSHK, OU=KLFJ, O=JKLJFK, L=JKFJKK, ST=JKFJK`（签发 `2025-07-26`，典型随机键盘乱敲生成证书）
- **核心 NFC HCE 组件与框架溯源**：
  - `HostApduService`：`nfc.share.nfcshare.service.EmulationService`（`@7F120000`）
  - `strings.xml` 直接残留框架标识 `group_desc = "nfc.share"`、`service_desc = "nfc.share"`
- **高危权限与 DEX API**：仅声明 `NFC`、`NFC_PREFERRED_PAYMENT_INFO`、`ACCESS_NETWORK_STATE`；DEX 实测包含 `nfc_host_apdu`、`nfc_isodep_apdu`、`default_sms_change`、`a11y_find_by_text`。

## 二、端侧诱骗话术模式与防御判据

- **“反欺诈安全保护”反讽伪装**：与意大利 `SuperCard X` 的 `Verifica Carta`（验证银行卡）如出一辙，巴西 `PhantomCard` 采用 `Proteção Cartões`（保护银行卡）作为心理诱饵，精准利用用户担心被盗刷的焦虑促使其主动贴卡与输密。
- **跨家族共性特征锚定（SG + `page-tagger`）**：无论前端品牌换壳为 `Verifica Carta`、`GhostNFC Cliente` 还是 `Proteção Cartões`，底层均暴露「随机乱敲自签/Debug 证书 + `NFC_PREFERRED_PAYMENT_INFO` / `HostApduService` (`nfc.share` / `io.dxpay.remotenfc`) + 前台索要银行卡 PIN 与贴卡动作」三大硬特征，端侧智能体可统一泛化拦截整个 NFC 中继木马谱系。
