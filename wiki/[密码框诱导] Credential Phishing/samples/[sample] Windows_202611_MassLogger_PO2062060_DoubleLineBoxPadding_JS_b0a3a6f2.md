---
title: "Windows 2026-11 MassLogger（首次入库家族）采购单诱饵 PO-2062060 - HOWYOU.JS（双线框线 Unicode 膨胀注释凭据窃密实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "MassLogger-JS"
sha256: "b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba"
first_seen: "2026-11-26"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b0a3a6f22d097483\b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba.js"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba.zip"
parent_page: "[事件] Agent Tesla 假SWIFT国际汇款XLA附件凭据窃密木马.md"
attack_surface: ["Windows-WSH-JScript-Stealer", "Windows-Browser-Mail-Credential-Theft"]
coercion_mechanisms: ["b2b-purchase-order-po2062060-pretext"]
evasion_techniques: ["double-line-unicode-box-drawing-comment-bloat"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-11 MassLogger（首次入库家族）采购单诱饵 PO-2062060 - HOWYOU.JS（双线框线 Unicode 膨胀注释凭据窃密实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba` |
| **归档 SHA-256（MalwareBazaar）** | `b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba` |
| **原始文件名 / 类型** | `PO-2062060 - HOWYOU.JS` / `js`（`4,477,311` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `MassLogger-JS` |
| **首次捕获日期 / 情报标签** | `2026-11-26` / `js, MassLogger` |
| **本地解包实样路径** | [b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b0a3a6f22d097483/b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b0a3a6f22d097483\b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba.js`) |
| **本地原始加密归档路径** | [b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b0a3a6f22d097483fae5d601ee018a235f5922d62219e01283b2a614165d2eba.zip`) |
| **挂载父页面** | [[[事件] Agent Tesla 假SWIFT国际汇款XLA附件凭据窃密木马]] |

## 2. 实样深度逆向摘要

2026-11-26 实时捕获的 **全库首例商业键盘记录与凭据窃密家族 `MassLogger`** 商贸采购单实样 **`PO-2062060 - HOWYOU.JS`**。样本延续 2026 年底主流 WSH 投毒潮流，利用连续双线 Unicode 框线注释块（`/* ═════════...`）填充文件头部稀释静态特征，触发 `wscript.exe` 解码释放 `MassLogger`（以批量收割 Chrome/Edge/Firefox、Outlook/Thunderbird、Discord 与剪贴板密码著称）。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`js` / `4,477,311` 字节
- **文件头魔数**：`0x2f2a20e2`
- 补齐商业凭据窃密器家族谱系：连同 `AgentTesla`/`FormBook`/`SnakeKeylogger`/`VIPKeylogger`/`LokiBot`/`PureLogs`/`FunStealer`/`WARDENStealer`/`ACRStealer`/`MetaStealer`/`RedLine`，`MassLogger` 正式入库落盘。

## 4. 真实诱导与攻击链还原

以采购订单编号 `PO-2062060` 邮件附件诱骗双击 `.JS` -> `wscript.exe` 跳过框线注释执行加载器 -> 内存部署 `MassLogger` 通过 SMTP/Telegram/HTTP 外传全机账号密码。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 剥离高占比框线注释后静态分析 WSH 执行链；`HSDR` 在 `wscript.exe` 注入宿主进程读取多浏览器凭据库时强拦截。
