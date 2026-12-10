---
title: "Eclectic Light macOS Quarantine、MACL 与 Provenance 扩展属性隔离防线与剥离机制"
category: "[高危权限诱导] Permission Inducement"
track: "高危权限诱导"
platform: "macOS"
subtypes: ["M3", "M1"]
date: "2025-12-05"
source_vendor: "The Eclectic Light Company"
source_url: "https://eclecticlight.co/2025/12/05/quarantine-macl-and-provenance-what-are-they-up-to/"
hop: "Hop 240A-240B"
schema_version: "v2.3"
tags: ["高危权限诱导", "macOS", "M3", "M1", "Hop240"]
---

# Eclectic Light macOS Quarantine、MACL 与 Provenance 扩展属性隔离防线与剥离机制

> **平台**：macOS ｜ **高危权限诱导子类**：`M3 / M1` ｜ **披露日期**：2025-12-05 ｜ **一手来源**：[Quarantine, MACL and provenance: what are they up to? - The Eclectic Light Company](https://eclecticlight.co/2025/12/05/quarantine-macl-and-provenance-what-are-they-up-to/)（The Eclectic Light Company）

## 1. §0 诱骗环节与行为序列

研究剖析了现代 macOS 文件与应用中并存的三类关键安全扩展属性：触发 Gatekeeper 首次检查与 App Translocation 的 com.apple.quarantine、用于隐私访问控制的 com.apple.macl 以及记录来源血缘的 com.apple.provenance。由于 com.apple.quarantine 本身不受系统保护且可被用户态命令（如 xattr -d/-cr）或终端 curl 下载轻松规避，恶意软件与 ClickFix 攻击链普遍通过诱导用户粘贴终端命令或拖拽运行，剥离隔离属性以绕过 Gatekeeper 深度审查。

- **典型诱饵与交互链**：ClickFix 网页或假安装器诱导在 Terminal 执行 curl 下载或 xattr 清除 com.apple.quarantine -> 规避 App Translocation 与 Gatekeeper 检查。

## 2. 四层端侧防御与检测矩阵（SCHEMA v2.3）

| 防御层 | 检测/处置要点 |
| --- | --- |
| **SG（静态/安装前拦截）** | 将脚本或安装器中包含 xattr -d/-c/-cr com.apple.quarantine 指令列为高置信度 Gatekeeper 绕过静态指标。 |
| **HSDR（运行时行为检测与阻断）** | 通过 Endpoint Security 监控 ES_EVENT_TYPE_NOTIFY_DELETEEXTATTR 对 com.apple.quarantine 的剥离操作及随后立即执行该二进制的攻击链。 |
| **page-tagger（界面/语义识别）** | 在浏览器与文档阅读场景识别要求复制含 xattr 或 curl 管道命令至终端执行的欺骗性“修复/安装步骤”。 |
| **3B Agent（端侧智能体研判与提示）** | 发现刚下载的文件被剥离隔离属性或仅携带 provenance 却缺失 quarantine 标记时，自动提升运行时研判警戒等级。 |

## 3. 一手参考来源

- [Quarantine, MACL and provenance: what are they up to? - The Eclectic Light Company](https://eclecticlight.co/2025/12/05/quarantine-macl-and-provenance-what-are-they-up-to/) — The Eclectic Light Company（2025-12-05）
