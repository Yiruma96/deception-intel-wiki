---
title: "Windows 2025-11 KoiStealer screen_0511_2025.lnk（截图伪装 + 字符串拼接 curl.exe 三载荷并发拉取实样）"
type: sample_analysis
track: "密码框诱导"
platform: "Windows"
family: "KoiStealer"
sha256: "996a5b62229d6be77f113e049f53ee2c915b512e21216a54af2fd765b474030c"
archive_sha256: "67c04de897e9f5df0070ee7e0e8ba298f8732b1d8e62d74c9d69d4780ebeed5d"
first_seen: "2025-11-16"
source_pool: "local_malwarebazaar_mac"
parent_event: "[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包.md"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\996a5b62229d6be7\screen_0511_2025.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\996a5b62229d6be77f113e049f53ee2c915b512e21216a54af2fd765b474030c.zip"
attack_surface: ["Windows-LNK-PowerShell-Curl-Chain", "Windows-Credential-Stealer-Chain"]
coercion_mechanisms: ["fake-screenshot-image-lure", "imageres-dll-icon-spoofing"]
evasion_techniques: ["abbreviated-powershell-comman-flag", "concatenated-curl-exe-invocation", "three-file-ps1-xml-js-staging"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2025-11 KoiStealer screen_0511_2025.lnk（截图伪装 + 字符串拼接 curl.exe 三载荷并发拉取实样）

> **实测定位**：Wave 38 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `996a5b62229d6be77f113e049f53ee2c915b512e21216a54af2fd765b474030c` |
| **原始交付文件名 / 归档** | `screen_0511_2025.zip` |
| **归属家族 / 赛道** | `KoiStealer` / **密码框诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2025-11-16`（来源：`local_malwarebazaar_mac`） |
| **实测样本大小** | `1,267` 字节 |
| **本地落盘路径（永久留存）** | [screen_0511_2025.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/996a5b62229d6be7/screen_0511_2025.zip) |
| **本地归档路径** | [996a5b62229d6be77f113e049f53ee2c915b512e21216a54af2fd765b474030c.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/996a5b62229d6be77f113e049f53ee2c915b512e21216a54af2fd765b474030c.zip) |
| **父级事件档案** | [[[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包]] |

## 2. 核心发现摘要

2025-11-16 捕获的 **`KoiStealer`** 截图诱饵快捷方式实样 `screen_0511_2025.zip` -> `screen_0511_2025.lnk`（3,703 字节，工作目录 `%programdata%`，借 `%SystemRoot%\System32\imageres.dll` 伪装系统图片图标）。命令行使用截断参数 `-comman` 绕过完整 `-command` 规则，先内存执行 `bKyFK8Nbhy9K.ps1`，再通过字符串拼接 **`& ('c'+'u'+'r'+'l.e'+'xe')`** 连续从 `techauto[.]net/js/` 拉取 `.xml` 与 `.js` 三重分段载荷，LNK Tracker 暴露构建机名 `desktop-zztft8i`。

## 3. 逆向与静态结构实证

- 多段抗正则命令行混淆：混合使用 PowerShell 截断参数 `-comman`、短写 `-useb` 与两套不同切片方式的 `curl.exe` 调用（`('c'+'u'+'r'+'l.e'+'xe')` 与 `('cu'+'rl'+'.e'+'xe')`）逃避静态子串规则。
- 三文件协同落地：单条命令在 `%programdata%` 同时触发 `bKyFK8Nbhy9K[.]ps1`、`BSm1xasjGZ2[.]xml`（来自 `opsonifiedZWG[.]php?q=9KD2x4mhzjn3`）与 `9KD2x4mhzjn3[.]js`，分别负责载荷解包、持久化配置与 `KoiStealer` 凭据收割。
- 图标与主机指纹：引用 `imageres[.]dll` 冒充名为 `screen_0511_2025` 的日期截图，内部留存构建机名 `desktop-zztft8i`。

## 4. 完整诱导与攻击链还原

以“2025-11-05 屏幕截图”压缩包诱导双击 `screen_0511_2025.lnk` -> 后台静默唤醒 PowerShell 在 `%programdata%` 拉取并联动 `.ps1`/`.xml`/`.js` -> 执行 `KoiStealer` 窃取浏览器保存密码、Cookie、VPN 与加密钱包凭据。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-LNK-PowerShell-Curl-Chain`, `Windows-Credential-Stealer-Chain`
- **诱导心理机制**：`fake-screenshot-image-lure`, `imageres-dll-icon-spoofing`
- **对抗逃逸特征**：`abbreviated-powershell-comman-flag`, `concatenated-curl-exe-invocation`, `three-file-ps1-xml-js-staging`
- **分层落地判定**：`SG` 解析 LNK UTF-16LE 参数，识别 `-comman` 截断参数、`('c'+'u'+'r'+'l` 类单字符拼接及 `imageres.dll` 图标伪装组合；`HSDR` 在 `powershell.exe` 连续拉起 `curl.exe` 向 `%programdata%` 写入 `.xml`/`.js` 并执行时立即阻断；`3B-Agent` 结合截图诱饵名与脚本落地反差定性。
