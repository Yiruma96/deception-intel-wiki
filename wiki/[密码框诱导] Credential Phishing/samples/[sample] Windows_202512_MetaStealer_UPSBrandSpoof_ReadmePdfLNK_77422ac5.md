---
title: "Windows 2025-12 MetaStealer 仿冒 UPS 物流域名双扩展名 LNK README.pdf.lnk（upsinfo2025.com + Edge 图标实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "MetaStealer-UPS-LNK"
sha256: "77422ac543b931046bc124864c2f9dbc0e132c65501f792135a4b7eefa1025cb"
first_seen: "2025-12-15"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\77422ac543b93104\77422ac543b931046bc124864c2f9dbc0e132c65501f792135a4b7eefa1025cb.lnk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\77422ac543b931046bc124864c2f9dbc0e132c65501f792135a4b7eefa1025cb.zip"
parent_page: "[事件] CoGUI中文背景钓鱼套件仿冒DHL等66品牌万余域名套取卡密.md"
attack_surface: ["Windows-LNK-Command-Execution", "Brand-Impersonation-Logistics-Phishing"]
coercion_mechanisms: ["ups-logistics-readme-pdf-double-ext-lure", "msedge-pdf-icon-masquerade"]
evasion_techniques: ["relative-path-cmd-lnk-execution", "ups-brand-lookalike-domain-pdf-masquerade"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2025-12 MetaStealer 仿冒 UPS 物流域名双扩展名 LNK README.pdf.lnk（upsinfo2025.com + Edge 图标实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `77422ac543b931046bc124864c2f9dbc0e132c65501f792135a4b7eefa1025cb` |
| **归档 SHA-256（MalwareBazaar）** | `77422ac543b931046bc124864c2f9dbc0e132c65501f792135a4b7eefa1025cb` |
| **原始文件名 / 类型** | `README.pdf.lnk` / `lnk`（`2,969` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `MetaStealer-UPS-LNK` |
| **首次捕获日期 / 情报标签** | `2025-12-15` / `lnk, metastealer` |
| **本地解包实样路径** | [77422ac543b931046bc124864c2f9dbc0e132c65501f792135a4b7eefa1025cb.lnk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/77422ac543b93104/77422ac543b931046bc124864c2f9dbc0e132c65501f792135a4b7eefa1025cb.lnk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\77422ac543b93104\77422ac543b931046bc124864c2f9dbc0e132c65501f792135a4b7eefa1025cb.lnk`) |
| **本地原始加密归档路径** | [77422ac543b931046bc124864c2f9dbc0e132c65501f792135a4b7eefa1025cb.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/77422ac543b931046bc124864c2f9dbc0e132c65501f792135a4b7eefa1025cb.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\77422ac543b931046bc124864c2f9dbc0e132c65501f792135a4b7eefa1025cb.zip`) |
| **挂载父页面** | [[[事件] CoGUI中文背景钓鱼套件仿冒DHL等66品牌万余域名套取卡密]] |

## 2. 实样深度逆向摘要

2025-12-15 捕获的仿冒国际物流巨头 **UPS** 的 **`MetaStealer` 双扩展名快捷方式 `README.pdf.lnk`**（2,969 字节，图标伪装 `msedge.exe`，编译机主机名指纹 `desktop-gm3ka0f`）。样本通过相对路径 `..\..\..\Windows\System32\cmd.exe` 访问仿冒域名 **`hxxps://upsinfo2025[.]com/download/dvmw[.]pdf`** 展示掩护运单并后台投放 `MetaStealer`，与 10 月末同构建主机（`desktop-gm3ka0f`）生成的仿 AnyDesk 变种 `7e842508` 形成跨月同源实证。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`lnk` / `2,969` 字节
- **文件头魔数**：`0x4c000000`
- **提取网络指标（已去活）**：`hxxps://upsinfo2025[.]com/download/dvmw[.]pdf, hxxps://www[.]ups[.]com`
- 跨月同机构建指纹实证：LNK 内部跟踪块暴露构建主机名 **`desktop-gm3ka0f`**（与 2025-10-29 `anydesck[.]net` 变种 `7e842508` 完全一致），印证同一团伙跨品牌批量产线。

## 4. 真实诱导与攻击链还原

冒充 UPS 快递异常处理通知发送含 `README.pdf.lnk` 压缩包 -> 双击经 `cmd.exe` 拉取 `upsinfo2025[.]com` 掩护 PDF 并执行 `MetaStealer` -> 窃取浏览器保存密码与支付卡信息。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `.pdf.lnk` 双扩展名 + Edge 图标 + `cmd.exe` 外链下载静态 100% 判黑；`HSDR` 阻断 `cmd.exe` 落地未知窃密体。
