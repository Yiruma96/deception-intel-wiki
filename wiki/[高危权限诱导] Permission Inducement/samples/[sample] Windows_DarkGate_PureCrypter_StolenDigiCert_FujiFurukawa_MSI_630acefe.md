---
title: "Windows DarkGate / PureCrypter 盗用越南富士古河工程 DigiCert 代码签名 6.72MB MSI 实样（630acefe）"
type: sample_analysis
track: "高危权限诱导"
platform: "Windows"
family: "DarkGate / PureCrypter"
sha256: "630acefe136ea2e4bb95211a214e4829d8cb59d4d948b09221e61acd278854bf"
first_seen: "2024-11-20"
source_pool: "live_malwarebazaar"
parent_event: "[事件] DarkGate借企业协作聊天投递脚本与AutoIt加载器入侵.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\630acefe136ea2e4\630acefe136ea2e4bb95211a214e4829d8cb59d4d948b09221e61acd278854bf.msi"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\630acefe136ea2e4bb95211a214e4829d8cb59d4d948b09221e61acd278854bf.zip"
attack_surface: ["Windows-Stolen-Enterprise-CodeSigning-Cert", "Windows-MSI-Loader"]
coercion_mechanisms: ["valid-digicert-enterprise-signature-trust-abuse"]
evasion_techniques: ["stolen-digicert-g4-cert-fuji-furukawa-vietnam", "6.72mb-purecrypter-msi-packing", "multi-family-darkgate-asyncrat-delivery"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows DarkGate / PureCrypter 盗用越南富士古河工程 DigiCert 代码签名 6.72MB MSI 实样（630acefe）

> **实测定位**：Wave 41 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `630acefe136ea2e4bb95211a214e4829d8cb59d4d948b09221e61acd278854bf` |
| **原始交付文件名 / 归档** | `740d3a.msi` |
| **归属家族 / 赛道** | `DarkGate / PureCrypter` / **高危权限诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2024-11-20`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `6,722,560` 字节 |
| **本地落盘路径（永久留存）** | [630acefe136ea2e4bb95211a214e4829d8cb59d4d948b09221e61acd278854bf.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/630acefe136ea2e4/630acefe136ea2e4bb95211a214e4829d8cb59d4d948b09221e61acd278854bf.msi) |
| **本地归档路径** | [630acefe136ea2e4bb95211a214e4829d8cb59d4d948b09221e61acd278854bf.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/630acefe136ea2e4bb95211a214e4829d8cb59d4d948b09221e61acd278854bf.zip) |
| **父级事件档案** | [[[事件] DarkGate借企业协作聊天投递脚本与AutoIt加载器入侵]] |

## 2. 核心发现摘要

6.72 MB 重型商业签名对抗实样 `740d3a.msi`（`630acefe`，关联 `DarkGate`、`AsyncRAT`、`PureCrypter` 及 C2 `167[.]114[.]47[.]186` / `api[.]ewfiles[.]net`）。该 MSI 盗用了越南大型工程企业 **`FUJI FURUKAWA E C VIETNAM CO LTD`** 由 **DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1** 签发的真实商业代码签名及 DigiCert 时间戳，穿透基于有效数字签名的终端白名单后释放 `PureCrypter` 与 `DarkGate` 远控。

## 3. 逆向与静态结构实证

- 盗用真实跨国工程企业 DigiCert 证书：二进制签名块完整携带 `DigiCertTrustedG4CodeSigningRSA4096SHA3842021CA1` 链与时间戳，关联实体为越南实体企业 `FUJI FURUKAWA E C VIETNAM CO LTD`——区别于空壳买证，属于典型“企业内网失陷导致私钥泄露”的盗签范式。
- 多家族商用免杀封装：同时关联 `PureCrypter` 商业加壳器、`DarkGate` 与 `AsyncRAT`，体量达 6.72 MB。

## 4. 完整诱导与攻击链还原

经 Teams/邮件社工链接诱导下载带有效 DigiCert 签名的 MSI -> 凭真实企业信誉跳过 SmartScreen 阻断 -> 解包 `PureCrypter` 内存注入 `DarkGate` / `AsyncRAT` 实现持久远控与凭据窃取。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-Stolen-Enterprise-CodeSigning-Cert`, `Windows-MSI-Loader`
- **诱导心理机制**：`valid-digicert-enterprise-signature-trust-abuse`
- **对抗逃逸特征**：`stolen-digicert-g4-cert-fuji-furukawa-vietnam`, `6.72mb-purecrypter-msi-packing`, `multi-family-darkgate-asyncrat-delivery`
- **分层落地判定**：`SG` 结合签名吊销清单（CRL/OCSP）与主体行业背离检测（工程建设企业证书签署来源不明的通用下载安装包）；`HSDR` 在已签名 MSI 运行后向无关系统进程执行进程镂空/内存注入并回连 `167[.]114[.]47[.]186` 时零延迟拦截（绝不盲信 DigiCert 白名单）；`3B-Agent` 综合定性。
