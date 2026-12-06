---
title: "macOS PyStealer（Objective-See 68.2MB bvxn LZFSE 压缩膨胀型 Python 窃密 DMG 实样）"
type: sample_analysis
track: "高危权限诱导"
platform: "macOS"
family: "PyStealer"
sha256: "a7cdc1565197a7bc7bfc5c14ab2de4db3617007681faf93661b950dc0bf3a2b5"
archive_sha256: "42e2d49c091548623661a484c8c39ebe871ae8b51cc0be87a43977aaf6808850"
first_seen: "2023-06-01"
source_pool: "local_objective_see"
parent_event: "[事件] Chropex无签名DMG内置动态GIF教程手把手诱导右键绕过Gatekeeper及开发者证书签名mobileconfig企业投递案.md"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a7cdc1565197a7bc\PyStealer_Empire_Transfer_12.3.23.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\PyStealer.zip"
attack_surface: ["macOS-DMG-Gatekeeper-Bypass", "macOS-PyInstaller-Bundle"]
coercion_mechanisms: ["cracked-utility-installer-lure", "gatekeeper-manual-override"]
evasion_techniques: ["lzfse-bvxn-dmg-compression", "68mb-runtime-bloat-evasion", "python-interpreter-bundling"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# macOS PyStealer（Objective-See 68.2MB bvxn LZFSE 压缩膨胀型 Python 窃密 DMG 实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `a7cdc1565197a7bc7bfc5c14ab2de4db3617007681faf93661b950dc0bf3a2b5` |
| **原始交付文件名 / 归档** | `PyStealer.zip` |
| **归属家族 / 赛道** | `PyStealer` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2023-06-01`（来源：`local_objective_see`） |
| **实测样本大小** | `69,870,628` 字节 |
| **本地落盘路径（永久留存）** | [PyStealer_Empire_Transfer_12.3.23.dmg](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a7cdc1565197a7bc/PyStealer_Empire_Transfer_12.3.23.dmg) |
| **本地归档路径** | [PyStealer.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/PyStealer.zip) |
| **父级事件档案** | [[[事件] Chropex无签名DMG内置动态GIF教程手把手诱导右键绕过Gatekeeper及开发者证书签名mobileconfig企业投递案]] |

## 2. 核心发现摘要

Objective-See 实收的大型 macOS 窃密镜像 `PyStealer`（单 DMG 体量达 **68.23 MB**，采用 Apple 专有 **`bvxn` LZFSE** 压缩算法封装整套 Python 运行时与依赖库）。该样本直接暴露纯 zlib 解压器在面对 LZFSE (`bvxn`) 压缩 DMG 时的静态盲区，同时借近 70 MB 庞大体量绕过多数云沙箱与网关 32–50 MB 文件大小上限。

## 3. 逆向与静态结构实证

- 专有压缩格式：文件头魔数 `6276786e00020000`（ASCII `bvxn`，Apple LZFSE 压缩块）+ 尾部 `koly` UDIF 尾表 + Protective MBR/Primary GPT 分区，常规 zlib 扫描器解压字节为 0 KB（必须挂载专用 LZFSE 解码器或依赖运行时 HSDR）。
- 体量规避：68,233 KB 的单一 DMG 与 `Start.dmg`（48 KB）形成 **1,400 倍体量跨度**，说明 macOS 窃密镜像在“极致迷你逃避特征”与“打包完整 Python/Electron 运行时超限绕过沙箱”两极分化。
- 证书缺失：未在未压缩段检出有效 Apple Developer ID 签名，需诱导用户手动突破 Gatekeeper 运行。

## 4. 完整诱导与攻击链还原

以大型破解软件或效率工具名义分发 68 MB LZFSE DMG 规避大小受限沙箱 -> 诱导右键/系统设置绕过 Gatekeeper -> 启动内嵌 Python 运行时执行浏览器 Cookie、钥匙串与钱包文件窃取。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`macOS-DMG-Gatekeeper-Bypass`, `macOS-PyInstaller-Bundle`
- **诱导心理机制**：`cracked-utility-installer-lure`, `gatekeeper-manual-override`
- **对抗逃逸特征**：`lzfse-bvxn-dmg-compression`, `68mb-runtime-bloat-evasion`, `python-interpreter-bundling`
- **分层落地判定**：`SG` 需补齐 Apple LZFSE (`bvxn`) DMG 解压支持并识别打包完整 Python 解释器却无商业公证签名的超大 DMG；`HSDR` 在内嵌 Python 进程挂载后批量读取 `~/Library/Keychains` 或 Chrome/Firefox 凭据目录时实时阻断（完全不受 68 MB 静态压缩外壳影响）；`page-tagger` 与 `3B-Agent` 联合校验下载来源与 Gatekeeper 人工放行动作。
