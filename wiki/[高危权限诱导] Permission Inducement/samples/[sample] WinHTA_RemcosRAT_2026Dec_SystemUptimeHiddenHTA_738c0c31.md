---
title: "[sample] WinHTA_RemcosRAT_2026Dec_SystemUptimeHiddenHTA_738c0c31（2026-12-05 RemcosRAT隐身HTA Cleanest.hta：伪装System Uptime无边框最小化隐藏任务栏释放远控）"
category: 高危权限诱导
platform: Windows/HTA
family: RemcosRAT
sha256: 738c0c3109d8dc74e9629a3438caba102b21ffded2d525ff9c9110fdc3325962
archive_sha256: 6722d7b44640f3b3fa0043d8ba26aa0faf4f0baefb4581edadf4919a98c861c2
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\738c0c3109d8dc74\738c0c3109d8dc74e9629a3438caba102b21ffded2d525ff9c9110fdc3325962.hta"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\738c0c3109d8dc74e9629a3438caba102b21ffded2d525ff9c9110fdc3325962.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - windows_mshta_application_execution
  - windows_rat_deployment
coercion_mechanisms:
  - system_uptime_utility_metadata_camouflage
evasion_techniques:
  - hta_border_none_caption_no_minimize_no_taskbar
  - mshta_living_off_the_land_wrapper
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Remcos RAT 假发票tar.lz与DBatLoader绕过UAC关闭Defender远控案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
---

# [sample] WinHTA_RemcosRAT_2026Dec_SystemUptimeHiddenHTA_738c0c31（2026-12-05 RemcosRAT隐身HTA Cleanest.hta：伪装System Uptime无边框最小化隐藏任务栏释放远控）

> **一句话画像**：**2026-12-05** 最新捕获的 `RemcosRAT` HTA 加载器 `Cleanest.hta`（7.66 KB）：在 `<HTA:APPLICATION>` 头中将自身伪装为 **`APPLICATIONNAME="System Uptime"`**，同时全开 **`BORDER="none" CAPTION="no" SHOWINTASKBAR="no" WINDOWSTATE="minimize" SYSMENU="no"`** 五重隐身属性，使 `mshta.exe` 运行时在桌面与任务栏彻底不可见并静默拉起 Remcos 远控。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `738c0c3109d8dc74e9629a3438caba102b21ffded2d525ff9c9110fdc3325962` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/HTA` / `RemcosRAT` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `Cleanest.hta` / `2026-12-05` / `7,664` 字节 |
| 文件形态 / 静态特征标记 | `hta` / `hta_hidden_window, doc_or_finance_lure` |
| 本地解包实体路径 | [738c0c3109d8dc74e9629a3438caba102b21ffded2d525ff9c9110fdc3325962.hta](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/738c0c3109d8dc74/738c0c3109d8dc74e9629a3438caba102b21ffded2d525ff9c9110fdc3325962.hta) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\738c0c3109d8dc74\738c0c3109d8dc74e9629a3438caba102b21ffded2d525ff9c9110fdc3325962.hta`) |
| 本地加密归档包（密码 `infected`） | [738c0c3109d8dc74e9629a3438caba102b21ffded2d525ff9c9110fdc3325962.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/738c0c3109d8dc74e9629a3438caba102b21ffded2d525ff9c9110fdc3325962.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\738c0c3109d8dc74e9629a3438caba102b21ffded2d525ff9c9110fdc3325962.zip`) |
| 挂载主事件档案 | [[[事件] Remcos RAT 假发票tar.lz与DBatLoader绕过UAC关闭Defender远控案]] |

## 2. 实际攻击手法与静态逆向实证

- **五重 UI 隐身属性实证**：直接从 HTA 头部提取 `<HTA:APPLICATION ID="SystemUptime" APPLICATIONNAME="System Uptime" BORDER="none" CAPTION="no" SHOWINTASKBAR="no" WINDOWSTATE="minimize" SYSMENU="no">`，与同期 `0770df32caae`（492 KB 大小写随机化 `<Hta:APplicaTiON ShOWinTaSkbaR="NO"...>`）共同刻画 2026 年 12 月 Remcos HTA 变体集群。
- **低体积高隐蔽脚本加载器**：仅 7.66 KB 即可完成无窗执行与二阶段远控加载，规避重型 PE 静态特征。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_mshta_application_execution, windows_rat_deployment`
  - 诱导/胁迫机制：`system_uptime_utility_metadata_camouflage`
  - 规避与对抗特征：`hta_border_none_caption_no_minimize_no_taskbar, mshta_living_off_the_land_wrapper`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：将 `<HTA:APPLICATION>` 中 `SHOWINTASKBAR="no"` + `WINDOWSTATE="minimize"` + `BORDER="none"`（不区分大小写）列为高危隐身 HTA 强信号。
  - **HSDR（高敏行为识别）**：实时监控 `mshta.exe` 派生子进程、外部网络拉取或内存注入 `RemcosRAT` 载荷。
