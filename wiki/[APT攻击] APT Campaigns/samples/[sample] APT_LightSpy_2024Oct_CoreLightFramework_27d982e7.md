---
title: "[sample] APT_LightSpy_2024Oct_CoreLightFramework_27d982e7（2024-10-30 LightSpy APT核心调度框架light.framework.zip：1.71MB跨iOS/macOS间谍插件主控引擎）"
category: APT攻击
platform: iOS/macOS-Framework
family: LightSpy-APT
sha256: 27d982e7d5dddebf3c6a6568f902b7da7bb72f5cda411d61020077db4a3fcbeb
archive_sha256: 383c811af20e33176d6a20fbf2255ef1c1e8aa42d9d4555e69ff5c2f492829ab
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\27d982e7d5dddebf\27d982e7d5dddebf3c6a6568f902b7da7bb72f5cda411d61020077db4a3fcbeb.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\27d982e7d5dddebf3c6a6568f902b7da7bb72f5cda411d61020077db4a3fcbeb.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - ios_macos_modular_apt_spyware_core
  - encrypted_c2_plugin_orchestrator
coercion_mechanisms:
  - watering_hole_news_site_exploit_or_trojan_loader
evasion_techniques:
  - core_framework_separates_loader_from_capabilities
  - 1_71mb_modular_plugin_orchestrator
solvable_layers:
  - SG
  - HSDR
parent_event: "[APT] LightSpy iOS WebKit漏洞模块化插件监控与破坏行动.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
---

# [sample] APT_LightSpy_2024Oct_CoreLightFramework_27d982e7（2024-10-30 LightSpy APT核心调度框架light.framework.zip：1.71MB跨iOS/macOS间谍插件主控引擎）

> **一句话画像**：**2024-10-30** 捕获的 **`LightSpy` APT 核心主控引擎实样 `light.framework.zip`**（1.71 MB）：作为整个间谍套件的中枢框架，负责与控制端加密通信、下发配置以及动态按需拉取/加载 `ShellCommand`、`SMSDelete`、`WifiList`、`PushMessage` 等下游功能插件，使初始一阶段植入体保持极小暴露面。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `27d982e7d5dddebf3c6a6568f902b7da7bb72f5cda411d61020077db4a3fcbeb` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `iOS/macOS-Framework` / `LightSpy-APT` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `light.framework.zip` / `2024-10-30` / `1,708,514` 字节 |
| 形态 / 签名链 / CodeSign ID | `Script/Archive` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `LightSpy, zip` |
| 本地解包实体路径 | [27d982e7d5dddebf3c6a6568f902b7da7bb72f5cda411d61020077db4a3fcbeb.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/27d982e7d5dddebf/27d982e7d5dddebf3c6a6568f902b7da7bb72f5cda411d61020077db4a3fcbeb.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\27d982e7d5dddebf\27d982e7d5dddebf3c6a6568f902b7da7bb72f5cda411d61020077db4a3fcbeb.zip`) |
| 本地加密归档包（密码 `infected`） | [27d982e7d5dddebf3c6a6568f902b7da7bb72f5cda411d61020077db4a3fcbeb.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/27d982e7d5dddebf3c6a6568f902b7da7bb72f5cda411d61020077db4a3fcbeb.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\27d982e7d5dddebf3c6a6568f902b7da7bb72f5cda411d61020077db4a3fcbeb.zip`) |
| 挂载主事件档案 | [[[APT] LightSpy iOS WebKit漏洞模块化插件监控与破坏行动]] |

## 2. 实际攻击手法与静态逆向实证

- **主控核心与功能插件彻底解耦**：主控 `light.framework` 自身不静态捆绑全部高危窃密模块，而是按目标身份（政企/媒体/金融）下发对应插件，有力验证了单一静态阶段无法看全高级 APT 意图，必须辅以运行期动态模块加载监控（`HSDR`）。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`ios_macos_modular_apt_spyware_core, encrypted_c2_plugin_orchestrator`
  - 诱导/胁迫机制：`watering_hole_news_site_exploit_or_trojan_loader`
  - 规避与对抗特征：`core_framework_separates_loader_from_capabilities, 1_71mb_modular_plugin_orchestrator`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：针对 `light.framework` 核心模块二进制结构与 C2 协议特征建立 APT 专属规则。
  - **HSDR（高敏行为识别）**：拦截异常进程从公网拉取加密插件压缩包并在用户态动态加载执行（`dlopen` 非法路径 Framework）。
