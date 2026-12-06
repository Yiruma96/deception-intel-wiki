---
title: "macOS Nul1Dropper（Universal Fat 双架构伪装 WindowServer LaunchAgent 驻留实样）"
type: sample_analysis
track: "高危权限诱导"
platform: "macOS"
family: "Nul1Dropper"
sha256: "c214746c74cae8ece8bdaf69aa05da4db6ce013f9e77452d1eed1a002fd9ba00"
archive_sha256: "aa9b8dcd3f7dd9172adbeecca236f707283fe4d9534eb3f7b3ba879089c8ab5d"
first_seen: "2024-01-01"
source_pool: "local_objective_see"
parent_event: "[事件] CVE-2021-30853恶意inetloc互联网位置书签指向本地file路径诱导访达双击零警告绕过Gatekeeper案.md"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c214746c74cae8ec\Nul1Dropper_mac_arm64"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Nul1Dropper.zip"
attack_surface: ["macOS-LaunchAgent-Persistence", "macOS-System-Service-Masquerade"]
coercion_mechanisms: ["apple-windowserver-name-spoofing"]
evasion_techniques: ["universal-fat-binary", "native-libcurl-c2", "local-healthcheck-probe"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# macOS Nul1Dropper（Universal Fat 双架构伪装 WindowServer LaunchAgent 驻留实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `c214746c74cae8ece8bdaf69aa05da4db6ce013f9e77452d1eed1a002fd9ba00` |
| **原始交付文件名 / 归档** | `Nul1Dropper.zip` |
| **归属家族 / 赛道** | `Nul1Dropper` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2024-01-01`（来源：`local_objective_see`） |
| **实测样本大小** | `85,238` 字节 |
| **本地落盘路径（永久留存）** | [Nul1Dropper_mac_arm64](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c214746c74cae8ec/Nul1Dropper_mac_arm64) |
| **本地归档路径** | [Nul1Dropper.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/Nul1Dropper.zip) |
| **父级事件档案** | [[[事件] CVE-2021-30853恶意inetloc互联网位置书签指向本地file路径诱导访达双击零警告绕过Gatekeeper案]] |

## 2. 核心发现摘要

Objective-See 实收的 `Nul1Dropper`（83 KB `Universal Fat` Mach-O，同时原生支持 Intel x86_64 与 Apple Silicon ARM64）。二进制通过 `libcurl.4.dylib` 实现 HTTPS 心跳探测（内置开发期本地探活地址 `hxxp://127[.]0[.]0[.]1:4444/health` 与动态模板 `hxxps://%s:%d%s`），并在用户目录植入伪装苹果核心图形服务的 **`com.apple.windowserver.helper.plist`** 实现静默自启。

## 3. 逆向与静态结构实证

- 持久化伪装路径：`%s/Library/LaunchAgents` 下直接生成 `com[.]apple[.]windowserver[.]helper[.]plist`（内置完整 Apple PropertyList 1.0 XML 模板），冒用 macOS 核心 `WindowServer` 命名规避人工核查。
- 网络与执行原语：静态链接 `/usr/lib/libcurl.4.dylib`，通过 `@__NSGetExecutablePath` 定位自身并调用 `@_chmod` 赋予可执行位，包含 `hxxp://127[.]0[.]0[.]1:4444/health`、`hxxps://%s/health`、`hxxps://%s:%d%s` 健康检查与载荷拉取端点。
- 双架构无签：魔数 `cafebabe00000002`（2 个架构切片），无有效 Apple 开发者签名。

## 4. 完整诱导与攻击链还原

社工诱导首次执行无签名双架构载荷 -> 读取自身路径并自复制赋权 -> 写入 `~/Library/LaunchAgents/com.apple.windowserver.helper.plist` 冒充苹果图形服务 -> 持续向 `/health` 端点轮询并拉取二阶段模块。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`macOS-LaunchAgent-Persistence`, `macOS-System-Service-Masquerade`
- **诱导心理机制**：`apple-windowserver-name-spoofing`
- **对抗逃逸特征**：`universal-fat-binary`, `native-libcurl-c2`, `local-healthcheck-probe`
- **分层落地判定**：`SG` 针对非 Apple 签名二进制硬编码 `com.apple.*` LaunchAgent plist 模板设立强异常规则（零误报高置信度指标）；`HSDR` 在 `~/Library/LaunchAgents` 创建 `com.apple.*` 前缀文件且写入进程无 Apple 平台签名时立即阻断；`3B-Agent` 关联自拷贝赋权与伪系统服务名判定持久化植入。
