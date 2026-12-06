---
title: "[sample] HTA能源账单伪装钓鱼 (mvmnext.onlineugyintezes.hta / 15edeebd) 2026-01 无边框高仿MVM桌面进度窗口与静默后台回传逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "MVM_HTA_Phish"
platform: "Windows"
sha256: "15edeebdfb017c116c53b8899492b36163764fb3c7cfc05f379231a1d8b790f0"
package: "mvmnext.onlineugyintezes.hta"
parent_event: "../[事件] 仿冒匈牙利国家能源MVM无边框HTA桌面应用进度条伪装静默下载执行后门案.md"
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\15edeebdfb017c11\\15edeebdfb017c116c53b8899492b36163764fb3c7cfc05f379231a1d8b790f0.hta"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\15edeebdfb017c116c53b8899492b36163764fb3c7cfc05f379231a1d8b790f0.zip"
sample_on_disk: true
attack_surface: ["windows_hta_borderless_ui_spoof", "windows_activex_wscript_shell", "windows_hidden_script_loader"]
coercion_mechanisms: ["brand_impersonation_mvm_energy_utility", "fake_480x380_centered_progress_dialog"]
evasion_techniques: ["hta_border_none_caption_no_camouflage", "hidden_child_shell_execution", "json_host_error_telemetry"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# [sample] HTA 能源账单伪装钓鱼 (`mvmnext.onlineugyintezes.hta` / `15edeebd`) 2026-01 无边框高仿 MVM 桌面进度窗口与静默后台加载逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 类型 / 首发时间 | **Windows HTA 界面伪装钓鱼 (2026-01-13)** → [仿冒匈牙利 MVM 无边框 HTA 进度条伪装案](../[事件]%20仿冒匈牙利国家能源MVM无边框HTA桌面应用进度条伪装静默下载执行后门案.md) |
| 完整 SHA-256 | `15edeebdfb017c116c53b8899492b36163764fb3c7cfc05f379231a1d8b790f0` |
| 载体与伪装名 | `mvmnext.onlineugyintezes.hta`（`8,485` 字节，窗口标题 `MVM Központ`，冒充匈牙利国家电力能源服务大厅） |
| 去活 C2 通道 | `hxxps://magyarszamla[.]online/fall_back`（载荷拉取）与 `hxxps://magyarszamla[.]online/error`（经 `MSXML2.ServerXMLHTTP.6.0` 上报 `ComputerName` 与 `UserName`） |
| 本地落盘样本路径 | [15edeebdfb017c116c53b8899492b36163764fb3c7cfc05f379231a1d8b790f0.hta](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/15edeebdfb017c11/15edeebdfb017c116c53b8899492b36163764fb3c7cfc05f379231a1d8b790f0.hta) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\15edeebdfb017c11\15edeebdfb017c116c53b8899492b36163764fb3c7cfc05f379231a1d8b790f0.hta`) |
| 本地加密归档包 | [15edeebdfb017c116c53b8899492b36163764fb3c7cfc05f379231a1d8b790f0.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/15edeebdfb017c116c53b8899492b36163764fb3c7cfc05f379231a1d8b790f0.zip)（密码 `infected`） |

## 2. 无边框居中企业应用窗伪装 + 5 次自动重试静默脚本执行

1. **彻底隐藏 `mshta.exe` 原生外观**：头部声明 `<hta:application border="none" caption="no" scroll="no" selection="no">`，载入时自动居中缩放至 `480×380` 像素并绘制深蓝企业徽章、自定义拖拽顶栏与蓝色动态进度条（`#statusText` / `#pFill`），视觉上酷似官方桌面客户端更新/对账程序。
2. **后台静默载荷拉取与失败遥测**：1 秒后自动触发 `beginProcess()`，通过 `WScript.Shell` / `WScript.Network` / `Scripting.FileSystemObject` 启动隐藏脚本宿主从远端拉取二阶段载荷（最多重试 5 次），任何异常均通过 JSON POST 将本机主机名与用户名回传至 `/error`。

## 3. 面向检测体系的分层可解决性与评审边界

- **四层全覆盖（✅）**：桌面端窗口宿主归属检测（`mshta.exe` 宿主渲染无边框假品牌客户端）叠加 **HSDR** 对 `mshta.exe` 派生隐藏脚本解释器与外联非信任域的行为监测，可在执行瞬间 100% 阻断。
