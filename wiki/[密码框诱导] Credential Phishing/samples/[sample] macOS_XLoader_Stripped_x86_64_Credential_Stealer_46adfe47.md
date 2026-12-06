---
title: "macOS XLoader（124KB 深度去符号 x86_64 Mach-O 凭据窃取与键盘记录实样）"
type: sample_analysis
track: "密码框诱导"
platform: "macOS"
family: "XLoader (FormBook macOS)"
sha256: "46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d"
archive_sha256: "73510fb2dd55c8d39fceccaac4a6c695e2db4ec3d4e19f47da648527ca4ab970"
first_seen: "2021-08-02"
source_pool: "local_malwarebazaar_mac"
parent_event: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\46adfe4740a12645\46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d.zip"
attack_surface: ["macOS-Native-MachO-Infostealer", "macOS-Keylogger-Clipboard-Stealer"]
coercion_mechanisms: ["fake-java-office-attachment-lure"]
evasion_techniques: ["heavy-string-encryption", "stripped-symbol-table", "minimal-libc-imports"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# macOS XLoader（124KB 深度去符号 x86_64 Mach-O 凭据窃取与键盘记录实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d` |
| **原始交付文件名 / 归档** | `46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d` |
| **归属家族 / 赛道** | `XLoader (FormBook macOS)` / **密码框诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2021-08-02`（来源：`local_malwarebazaar_mac`） |
| **实测样本大小** | `127,824` 字节 |
| **本地落盘路径（永久留存）** | [46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/46adfe4740a12645/46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d) |
| **本地归档路径** | [46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/46adfe4740a126455c1a022e835de74f7e3cf59246ca66aa4e878bf52e11645d.zip) |
| **父级事件档案** | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 核心发现摘要

跨平台 MaaS `FormBook` 的 macOS 演进版 **`XLoader`** 实样（124 KB `x86_64` 64 位 Mach-O，魔数 `cffaedfe07000001`）。静态反汇编/字符串审验显示该样本采用了极度彻底的符号剥离与全量字符串加密（仅依赖 `/usr/lib/libSystem.B.dylib` 与 `/usr/lib/dyld`，明文区几乎为零），是 macOS 端“纯静态字符串特征全面失效”的典型对抗样本。

## 3. 逆向与静态结构实证

- 极限静态对抗：124 KB 完整可执行体中未暴露任何明文 URL、API 路径或提示文案，导入依赖被压至仅剩 `/usr/lib/dyld` 与 `/usr/lib/libSystem.B.dylib`，所有高敏框架与 C2 均在运行时动态解密解析。
- 跨平台 MaaS 联动：与 Wave 33 Windows `FormBook` `.wsf`（`d8911e00`）构成跨 Windows/macOS 同家族实证对照，印证商业化窃密套件通过伪装财务对账单或跨平台 Java/办公附件同时收割双端凭据。
- 无签名风险：未携带有效 Apple Developer ID 签名，需配合社工欺骗或旧版系统/Java 渠道落地。

## 4. 完整诱导与攻击链还原

以跨平台发票/对账单或假 Java 包投递至 macOS -> 诱导打开后释放无签名 124 KB `XLoader` Mach-O -> 运行时解密内存配置并驻留 `LaunchAgents` -> 后台窃取浏览器保存密码、剪贴板与键盘击键。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`macOS-Native-MachO-Infostealer`, `macOS-Keylogger-Clipboard-Stealer`
- **诱导心理机制**：`fake-java-office-attachment-lure`
- **对抗逃逸特征**：`heavy-string-encryption`, `stripped-symbol-table`, `minimal-libc-imports`
- **分层落地判定**：`SG` 针对“高熵加密代码段 + 极简 `libSystem.B.dylib` 单依赖 + 全量去符号 + 无有效商业签名”组合赋予高静态可疑分；`HSDR` 在其运行时动态加载敏感框架、读取浏览器密码库或注册 `CGEventTap` 键盘钩子时精准拦截；`3B-Agent` 结合邮件/文档下载源与异常运行时 API 解析确认为高危窃密体。
