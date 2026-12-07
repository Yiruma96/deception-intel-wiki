---
type: sample-analysis
title: "macOS 2026-12-06 Poseidon Stealer 伪装磁盘工具更新 magicdisk_update（2026-12-06 实时 Go 编译 Mach-O，与同日 Obj-C 变体构成双技术栈对照实样）"
track: "密码框诱导"
platform: "macOS"
family: "PoseidonStealer-Go-MachO"
sha256: "f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630"
sample_date: "2026-12-06"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f9260b6f0bca776f/f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630.macho"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630.zip"
parent_page: "[事件] Poseidon macOS窃密木马借Google搜索广告冒充热门工具分发.md"
attack_surface: ["macOS-MachO-Stealer", "macOS-Fake-Utility-Update"]
coercion_mechanisms: ["macos-fake-magicdisk-utility-update-lure"]
evasion_techniques: ["golang-compiled-macos-stealer-binary", "same-day-go-and-objc-dual-toolchain-polymorphism"]
solvable_layers: ["HSDR", "3B-Agent"]
---

# macOS 2026-12-06 Poseidon Stealer 伪装磁盘工具更新 magicdisk_update（2026-12-06 实时 Go 编译 Mach-O，与同日 Obj-C 变体构成双技术栈对照实样）

> 归属主线：`密码框诱导` | 平台：`macOS` | 家族：`PoseidonStealer-Go-MachO` | 关联事件页：[[[事件] Poseidon macOS窃密木马借Google搜索广告冒充热门工具分发]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630` |
| **归档 SHA-256（MalwareBazaar）** | `f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630` |
| **原始样本名 / 格式 / 体积** | `magicdisk_update_f9260b6f0bca.macho` / `macho` / `3,613,824` bytes |
| **捕获时间 / 家族标签** | `2026-12-06` / `PoseidonStealer-Go-MachO` |
| **本地解压样本路径（永久留存）** | [f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/f9260b6f0bca776f/f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630.macho) |
| **本地原始加密归档（永久留存）** | [f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-12-06（**采集当日最新在野实时样本**）捕获的 macOS 活跃窃密家族 **`Poseidon Stealer` 仿磁盘工具升级载荷 `magicdisk_update`**（Go 语言编译 Mach-O，检出 `go/build`、`net/http` 及 Go 运行时 Unicode 字符表特征）。令人瞩目的是，同一天（2026-12-06）`Poseidon` 同步投放了 Go 编译的 `magicdisk_update` 与 Objective-C ARM64 编译的 `docsendinstaller_update09cc`（`9a30421a`），实证头部 macOS 窃密 MaaS 已在生产环境并行维护**多语言异构编译链（Go + Obj-C + C++）**以瓦解基于编译器指纹的单一静态规则！

### 实测字节级取证证据
- 2026-12-06 Go 运行时 Mach-O 铁证：样本名 `magicdisk_update_f9260b6f0bca`，内含 `hxxps://go[.]dev/doc/godebug`、`net/http`、`go/build` 及 Go runtime 符号段。

## 3. 端到端诱骗与执行链条

通过搜索广告/假更新弹窗诱导 macOS 用户下载运行 `magicdisk_update` -> 弹出高仿系统密码框骗取开机密码 -> 窃取 Keychain、Safari/Chrome Cookies 与加密钱包助记词并通过 Go `net/http` 回传。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对未公证且以 `*update*` 命名的 Go Mach-O 结合静态风险打分预警；核心由 `HSDR` 在该二进制派生 `osascript` 弹出系统密码框、调用 `dscl` 验密或读取 `login.keychain-db` 时精准阻断。
