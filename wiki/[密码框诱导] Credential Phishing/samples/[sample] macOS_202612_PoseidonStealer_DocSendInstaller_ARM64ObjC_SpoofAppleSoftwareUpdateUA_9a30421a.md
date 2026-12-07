---
type: sample-analysis
title: "macOS 2026-12-06 Poseidon Stealer 伪装 DocSend 安装器（371 KB 原生 ARM64 Obj-C Mach-O，直连 Security.framework 并伪造 Apple 官方软件更新 User-Agent 实样）"
track: "密码框诱导"
platform: "macOS"
family: "PoseidonStealer-ObjC-ARM64-MachO"
sha256: "9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c"
sample_date: "2026-12-06"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9a30421a755d23c6/9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c.macho"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c.zip"
parent_page: "[事件] Poseidon macOS窃密木马借Google搜索广告冒充热门工具分发.md"
attack_surface: ["macOS-ARM64-MachO-Stealer", "macOS-Keychain-Framework-Abuse"]
coercion_mechanisms: ["forged-docsend-document-viewer-installer-update-lure"]
evasion_techniques: ["native-arm64-objectivec-macho-cffaedfe", "spoofed-apple-softwareupdate-user-agent", "direct-security-framework-keychain-linking"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# macOS 2026-12-06 Poseidon Stealer 伪装 DocSend 安装器（371 KB 原生 ARM64 Obj-C Mach-O，直连 Security.framework 并伪造 Apple 官方软件更新 User-Agent 实样）

> 归属主线：`密码框诱导` | 平台：`macOS` | 家族：`PoseidonStealer-ObjC-ARM64-MachO` | 关联事件页：[[[事件] Poseidon macOS窃密木马借Google搜索广告冒充热门工具分发]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c` |
| **归档 SHA-256（MalwareBazaar）** | `9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c` |
| **原始样本名 / 格式 / 体积** | `docsendinstaller_update09cc_9a30421a755d.macho` / `macho` / `370,960` bytes |
| **捕获时间 / 家族标签** | `2026-12-06` / `PoseidonStealer-ObjC-ARM64-MachO` |
| **本地解压样本路径（永久留存）** | [9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/9a30421a755d23c6/9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c.macho) |
| **本地原始加密归档（永久留存）** | [9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/9a30421a755d23c6df57dd0d4af6d3526fc6dbb9f34638f82cd1bfeefefa296c.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-12-06 实时捕获的 **`Poseidon Stealer` 原生 Apple Silicon（ARM64，`0xcffaedfe`）Objective-C 窃密样本 `docsendinstaller_update09cc`**（371 KB）。攻击者精准瞄准创投、法务与 Web3 商业路演常用的 `DocSend` 文档分享平台，将 Bundle 标识伪造为 **`com.docsendinstaller.update.09cc`**；二进制直接动态链接苹果原生 **`/System/Library/Frameworks/Security.framework/Versions/A/Security`** 以操作钥匙串，并在 `NSURLRequest` 发起 C2 回传时将 HTTP `User-Agent` 伪造为苹果官方系统更新客户端 **`com.apple.SoftwareUpdate/1.0`**，刻意混淆网络流量审计！

### 实测字节级取证证据
- ARM64 Obj-C + Security.framework + 伪苹果官方更新 UA 铁证：`0xcffaedfe`（370,960 字节），直出 `com[.]docsendinstaller[.]update[.]09cc`、`/System/Library/Frameworks/Security[.]framework/Versions/A/Security`、`User-Agent`、`com[.]apple[.]SoftwareUpdate/1[.]0`、`NSHTTPURLResponse`。

## 3. 端到端诱骗与执行链条

以商业 BP/合同审阅名义诱骗 Mac 用户下载假 DocSend 更新包 -> 运行原生 ARM64 Obj-C 二进制 -> 弹假系统密码框并直调 `Security.framework` 窃取钥匙串与浏览器凭据 -> 冒充 `com.apple.SoftwareUpdate/1.0` 外传。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对非 Apple 签名二进制却硬编码 `User-Agent: com.apple.SoftwareUpdate/1.0` 并链接 `Security.framework` 100% 静态判黑；`HSDR` 阻断未知进程弹密码窗并访问钥匙串后伪装系统进程外连。
