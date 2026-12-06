---
title: "俄 FSB Turla / Amadey 乌克兰定向脚本 nnas.ps1（597KB 内嵌 Base64 PE 执行 av.exe + 被黑 WordPress 回传实样）"
type: sample_analysis
track: "APT攻击"
platform: "Windows"
family: "Turla / Amadey (UKR)"
sha256: "d7e528b55b2eeb6786509664a70f641f14d0c13ceec539737eef26857355536e"
first_seen: "2024-12-11"
source_pool: "live_malwarebazaar"
parent_event: "[APT] Turla Secret Blizzard ApolloShadow 运营商中间人劫持安装伪造根证书.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d7e528b55b2eeb67\d7e528b55b2eeb6786509664a70f641f14d0c13ceec539737eef26857355536e.ps1"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d7e528b55b2eeb6786509664a70f641f14d0c13ceec539737eef26857355536e.zip"
attack_surface: ["Windows-PowerShell-Embedded-PE", "Web-Compromised-WP-C2"]
coercion_mechanisms: ["ukraine-targeted-staged-script-implant"]
evasion_techniques: ["597kb-inline-base64-pe-embedding", "fake-av-exe-execution-capture", "compromised-wordpress-wp-login-exfil"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# 俄 FSB Turla / Amadey 乌克兰定向脚本 nnas.ps1（597KB 内嵌 Base64 PE 执行 av.exe + 被黑 WordPress 回传实样）

> **实测定位**：Wave 41 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `d7e528b55b2eeb6786509664a70f641f14d0c13ceec539737eef26857355536e` |
| **原始交付文件名 / 归档** | `nnas.ps1` |
| **归属家族 / 赛道** | `Turla / Amadey (UKR)` / **APT攻击**（`Windows`） |
| **首次捕获 / 归档日期** | `2024-12-11`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `597,018` 字节 |
| **本地落盘路径（永久留存）** | [d7e528b55b2eeb6786509664a70f641f14d0c13ceec539737eef26857355536e.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/d7e528b55b2eeb67/d7e528b55b2eeb6786509664a70f641f14d0c13ceec539737eef26857355536e.ps1) |
| **本地归档路径** | [d7e528b55b2eeb6786509664a70f641f14d0c13ceec539737eef26857355536e.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/d7e528b55b2eeb6786509664a70f641f14d0c13ceec539737eef26857355536e.zip) |
| **父级事件档案** | [[[APT] Turla Secret Blizzard ApolloShadow 运营商中间人劫持安装伪造根证书]] |

## 2. 核心发现摘要

2024-12-11 捕获的俄罗斯 **`Turla`** 借道犯罪僵尸网络 `Amadey` 面向乌克兰目标（标签 `UKR`）投放的 597 KB 自包含侦察与执行脚本 `nnas.ps1`（`d7e528b5`）。脚本在头部将完整 Windows PE 编码为超长 Base64 字符串（`FromBase64String('TVqQAA...')`），收集目录信息并执行伪装为杀毒扫描器的 **`./av.exe *>&1`** 捕获全部标准输出与错误流，最终将二进制/目录/执行回显拼合编码后 POST 至被攻陷 WordPress 网站的伪登录接口 **`hxxps://citactica[.]com/wp-content/wp-login[.]php`**。

## 3. 逆向与静态结构实证

- 犯罪基础设施借壳（Turla + Amadey）：与微软/曼迪昂特披露的 Turla 寄生 `Amadey` 僵尸网络定向切入乌克兰军事/政务终端的战术高度吻合。
- 伪装 `wp-login.php` 数据回传：将 `Get-ChildItem` 与 `./av.exe *>&1` 全量执行输出 Base64 编码后通过 `Invoke-RestMethod -Method Post` 发往 `citactica[.]com/wp-content/wp-login[.]php`（刻意放置在 `/wp-content/` 下的假登录端点伪装正常网站后台流量）。

## 4. 完整诱导与攻击链还原

经 `Amadey` 或定向钓鱼落地 597 KB `nnas.ps1` -> 解码执行内嵌 PE 并运行 `./av.exe` 采集环境与敏感输出 -> 统一 Base64 打包 POST 回传失陷 WordPress 节点 `citactica[.]com/wp-content/wp-login.php`。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-PowerShell-Embedded-PE`, `Web-Compromised-WP-C2`
- **诱导心理机制**：`ukraine-targeted-staged-script-implant`
- **对抗逃逸特征**：`597kb-inline-base64-pe-embedding`, `fake-av-exe-execution-capture`, `compromised-wordpress-wp-login-exfil`
- **分层落地判定**：`SG` 针对 `.ps1` 内嵌超长 `FromBase64String('TVqQAA...')` 并向 `/wp-content/wp-login.php` POST 回传执行输出直接判黑；`HSDR` 在 PowerShell 落地执行 `av.exe` 并将全量回显外传至陌生 WordPress 站点时强制阻断。
