---
title: "Windows 2026-08 银狐 ValleyRAT 2.60 MB 光盘映像 .img（首次覆盖 .img 载体 + LIBCARES-2.DLL / RESMONITOR.DLL 白加黑侧载实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Windows"
family: "ValleyRAT-IMG-Sideload"
sha256: "284f42eea6c7ef572626ab93490a0f1e4d96ced9efc1383622b6fbefe9e9b32c"
first_seen: "2026-08-31"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\284f42eea6c7ef57\284f42eea6c7ef572626ab93490a0f1e4d96ced9efc1383622b6fbefe9e9b32c.img"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\284f42eea6c7ef572626ab93490a0f1e4d96ced9efc1383622b6fbefe9e9b32c.zip"
parent_page: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-IMG-DiskMount-MotWBypass", "Windows-DLL-Sideloading"]
coercion_mechanisms: ["date-numbered-archive-disk-image-mount"]
evasion_techniques: ["raw-img-virtual-drive-motw-bypass", "libcares2-resmonitor-dll-sideloading"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-08 银狐 ValleyRAT 2.60 MB 光盘映像 .img（首次覆盖 .img 载体 + LIBCARES-2.DLL / RESMONITOR.DLL 白加黑侧载实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `284f42eea6c7ef572626ab93490a0f1e4d96ced9efc1383622b6fbefe9e9b32c` |
| **归档 SHA-256（MalwareBazaar）** | `284f42eea6c7ef572626ab93490a0f1e4d96ced9efc1383622b6fbefe9e9b32c` |
| **原始文件名 / 类型** | `z1020260831_921537_F4B82C6D3A19.img` / `img`（`2,609,152` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `ValleyRAT-IMG-Sideload` |
| **首次捕获日期 / 情报标签** | `2026-08-31` / `img, ValleyRAT` |
| **本地解包实样路径** | [284f42eea6c7ef572626ab93490a0f1e4d96ced9efc1383622b6fbefe9e9b32c.img](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/284f42eea6c7ef57/284f42eea6c7ef572626ab93490a0f1e4d96ced9efc1383622b6fbefe9e9b32c.img) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\284f42eea6c7ef57\284f42eea6c7ef572626ab93490a0f1e4d96ced9efc1383622b6fbefe9e9b32c.img`) |
| **本地原始加密归档路径** | [284f42eea6c7ef572626ab93490a0f1e4d96ced9efc1383622b6fbefe9e9b32c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/284f42eea6c7ef572626ab93490a0f1e4d96ced9efc1383622b6fbefe9e9b32c.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\284f42eea6c7ef572626ab93490a0f1e4d96ced9efc1383622b6fbefe9e9b32c.zip`) |
| **挂载父页面** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 实样深度逆向摘要

2026-08-31 捕获的 **全库首例 `.img` 磁盘映像诱骗载体**——国内及跨境高频远控 **`ValleyRAT`（银狐系）** `z1020260831_921537_F4B82C6D3A19.img`（2.60 MB，同期见假询价单 `z3RFQ-20260820-4828_pdf.img`）。解析 `.img` FAT/UDF 分区内容可见，攻击者打包了带时间戳命名的白签名程序 **`20260831.921537.F4B82C6D3A19.EXE`** 与成套运行库/劫持库 **`LIBCARES-2.DLL`、`RESMONITOR.DLL`、`MSVCP140.DLL`、`VCRUNTIME140.DLL`**，利用 Windows 双击自动挂载 `.img` 剥离 MotW 标记并执行白加黑 DLL 侧载，补齐银狐跨 PDF→COS→ISO→LNK(`winrm.cmd`)→IMG 的完整全载体谱系。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`img` / `2,609,152` 字节
- **文件头魔数**：`0x00000000`
- **提取网络指标（已去活）**：`hxxp://crl[.]microsoft[.]com/pki/crl/products/MicRooCerAut2011_2011_03_22[.]crl0^, hxxp://crl[.]microsoft[.]com/pki/crl/products/MicRooCerAut2011_2011_03_22[.]crl0^+R0P0N+0Bhxxp://www[.]microsoft, hxxp://crl[.]microsoft[.]com/pki/crl/products/MicRooCerAut_2010-06-23[.]crl0Z, hxxp://crl[.]microsoft[.]com/pki/crl/products/MicRooCerAut_2010-06-23[.]crl0Z+N0L0J+0`
- `.img` 磁盘映像白加黑结构实证：内部并列 `20260831[.]921537[.]F4B82C6D3A19[.]EXE` + `LIBCARES-2[.]DLL` + `RESMONITOR[.]DLL` + `VCRUNTIME140[.]DLL`。

## 4. 真实诱导与攻击链还原

以日期单据/询价单命名发送 `.img` -> 受害者双击由系统自动挂载为虚拟盘并脱离 MotW 保护 -> 点击内部伪装 EXE 触发 `LIBCARES-2.DLL`/`RESMONITOR.DLL` 侧载植入 `ValleyRAT`。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对外来 `.img` 内含未知 EXE 与非系统路径 DLL 捆绑直接判黑；`HSDR` 对刚挂载虚拟磁盘内启动白程序加载同目录未签名 DLL 实施零容忍拦截。
