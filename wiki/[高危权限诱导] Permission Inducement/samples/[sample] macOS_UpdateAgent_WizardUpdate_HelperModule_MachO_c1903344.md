---
title: "macOS UpdateAgent / WizardUpdate HelperModule（90.7KB 隐匿无签名持久化投放模块实样）"
type: sample_analysis
track: "高危权限诱导"
platform: "macOS"
family: "UpdateAgent/WizardUpdate"
sha256: "c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5"
archive_sha256: "3ec6b832b8942b877d370b219489e95280923c1ce0dd1f0aa78e4d73ecad2f9f"
first_seen: "2021-10-22"
source_pool: "local_malwarebazaar_mac"
parent_event: "[事件] CVE-2021-30657无Mach-O纯脚本应用捆绑包伪装访达文档图标诱导双击零告警击穿Gatekeeper与公证案.md"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c19033444f29cb39\c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5.zip"
attack_surface: ["macOS-Fake-Updater-Dropper", "macOS-Adware-To-Backdoor"]
coercion_mechanisms: ["fake-system-helper-masquerade", "bundled-software-installer-lure"]
evasion_techniques: ["nested-zip-payload", "unsigned-cpp-macho", "staged-second-payload-fetch"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# macOS UpdateAgent / WizardUpdate HelperModule（90.7KB 隐匿无签名持久化投放模块实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5` |
| **原始交付文件名 / 归档** | `c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5` |
| **归属家族 / 赛道** | `UpdateAgent/WizardUpdate` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2021-10-22`（来源：`local_malwarebazaar_mac`） |
| **实测样本大小** | `13,829` 字节 |
| **本地落盘路径（永久留存）** | [c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c19033444f29cb39/c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5) |
| **本地归档路径** | [c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/c19033444f29cb397cb64feed48c8343010c07565eb9c74f570dd4bca6fecee5.zip) |
| **父级事件档案** | [[[事件] CVE-2021-30657无Mach-O纯脚本应用捆绑包伪装访达文档图标诱导双击零告警击穿Gatekeeper与公证案]] |

## 2. 核心发现摘要

`UpdateAgent` / `WizardUpdate` 家族经典二阶段载荷 `HelperModule`（压缩 ZIP 13 KB，内含 90,768 字节 `x86_64` C++ Mach-O，魔数 `cffaedfe 07000001`）。该家族以假装常用软件更新器或系统助手切入 macOS，先绕过 Gatekeeper 落地驻留，再按云端指令升级投放高危广告劫持或窃密二阶段载荷。

## 3. 逆向与静态结构实证

- 二进制结构：`x86_64` 64 位 Mach-O（90,768 B），链接 `/usr/lib/libc++.1.dylib` 与 `/usr/lib/dyld`，含 `__gcc_except_tab` 与 `__unwind_info` 段，无 Apple Developer ID 商业签名。
- 名称伪装：仅以中性系统组件名 `HelperModule` 封装于归档内，落地至用户目录后与合法应用 Helper 高度混淆。
- 历史演进定位：`UpdateAgent` 是从早期 macOS 假 Flash/PDF 更新器向现代云端分阶段加载器演进的代表，后续被 AMOS/MacSync 进一步简化为无文件脚本链。

## 4. 完整诱导与攻击链还原

伪装软件更新包诱导用户允许运行 -> 释放嵌套 `HelperModule` 二进制并建立驻留 -> 采集主机硬件与浏览器指纹回传 -> 按需拉取下游广告劫持或窃密载荷。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`macOS-Fake-Updater-Dropper`, `macOS-Adware-To-Backdoor`
- **诱导心理机制**：`fake-system-helper-masquerade`, `bundled-software-installer-lure`
- **对抗逃逸特征**：`nested-zip-payload`, `unsigned-cpp-macho`, `staged-second-payload-fetch`
- **分层落地判定**：`SG` 识别无签名 `HelperModule` 类伪系统命名二进制；`HSDR` 监控非 `/Applications` 路径释放的 Mach-O 写入 `LaunchAgents` 或修改浏览器配置；`3B-Agent` 结合诱饵安装器来源与二阶段下载行为综合判黑。
