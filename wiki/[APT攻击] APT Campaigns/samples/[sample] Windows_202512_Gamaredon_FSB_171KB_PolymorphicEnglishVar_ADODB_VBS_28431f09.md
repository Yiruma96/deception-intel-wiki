---
type: sample-analysis
title: "Windows 2025-12 俄罗斯 FSB Gamaredon（Aqua Blizzard）171 KB 高度多态英文词变量 VBS 载荷（碎片化拼装 adodb + 直连 107[.]189[.]19[.]48 实样）"
track: "APT攻击"
platform: "Windows"
family: "Gamaredon-Polymorphic-VBS"
sha256: "28431f09c87116adacac29abcd65757f6416110c6ee880011664283ef9e1ec2c"
sample_date: "2025-12-02"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/28431f09c87116ad/28431f09c87116adacac29abcd65757f6416110c6ee880011664283ef9e1ec2c.vbs"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/28431f09c87116adacac29abcd65757f6416110c6ee880011664283ef9e1ec2c.zip"
parent_page: "[APT] Gamaredon Aqua Blizzard HTML走私与LNK多阶段定向渗透.md"
attack_surface: ["Windows-WSH-VBScript-Dropper", "APT-HighTempo-Polymorphic-Engine"]
coercion_mechanisms: ["ukrainian-military-govt-lure-staged-vbs"]
evasion_techniques: ["per-victim-english-dictionary-variable-polymorphism", "character-chunk-adodb-assembly-plus-junk-math"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2025-12 俄罗斯 FSB Gamaredon（Aqua Blizzard）171 KB 高度多态英文词变量 VBS 载荷（碎片化拼装 adodb + 直连 107[.]189[.]19[.]48 实样）

> 归属主线：`APT攻击` | 平台：`Windows` | 家族：`Gamaredon-Polymorphic-VBS` | 关联事件页：[[[APT] Gamaredon Aqua Blizzard HTML走私与LNK多阶段定向渗透]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `28431f09c87116adacac29abcd65757f6416110c6ee880011664283ef9e1ec2c` |
| **归档 SHA-256（MalwareBazaar）** | `28431f09c87116adacac29abcd65757f6416110c6ee880011664283ef9e1ec2c` |
| **原始样本名 / 格式 / 体积** | `payload.vbs` / `vbs` / `180,667` bytes |
| **捕获时间 / 家族标签** | `2025-12-02` / `Gamaredon` |
| **本地解压样本路径（永久留存）** | [28431f09c87116adacac29abcd65757f6416110c6ee880011664283ef9e1ec2c.vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/28431f09c87116ad/28431f09c87116adacac29abcd65757f6416110c6ee880011664283ef9e1ec2c.vbs) |
| **本地原始加密归档（永久留存）** | [28431f09c87116adacac29abcd65757f6416110c6ee880011664283ef9e1ec2c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/28431f09c87116adacac29abcd65757f6416110c6ee880011664283ef9e1ec2c.zip) |

## 2. 核心逆向发现与攻击手法剖析

2025-12-02 实时捕获的 **俄罗斯联邦安全局（FSB）克里米亚分支 `Gamaredon`（Aqua Blizzard / Primitive Bear，全球行动频次最高的国家级 APT）171 KB 自动化多态脚本 `payload.vbs`**。样本高度体现了 `Gamaredon` 标志性的服务端逐受害者即时多态引擎：所有变量均由“随机英文词+3位数字字母后缀”自动生成（`indifferentXZ3`、`miserableA2j`、`continentalGDW`），通篇插入 `Int((4708 * Rnd) + 2878)` 等海量无意义算术与伪条件判断，同时将敏感 COM 名按 1–2 字符碎片化拼装（`miserableA2j + "a"` -> `+ "do"` -> `+ "db"`）与动态 C2 **`hxxp://107[.]189[.]19[.]48`** 建立通信拉取下一阶段 `PteroLNK`/`PteroStew` 后门！

### 实测字节级取证证据
- 多态词典变量 + 碎片化 `adodb` + C2 实证：`miserableA2j = miserableA2j + 'a' ... + 'do' ... + 'db'`、`coilG6C.setRequestHeader`、`hxxp://107[.]189[.]19[.]48`（171,787 字节）。

## 3. 端到端诱骗与执行链条

由 `Gamaredon` 军政 HTML 走私/LNK 落地并运行 171 KB 多态 `payload.vbs` -> 绕过静态哈希与关键词扫描 -> 拼装 `ADODB`/`XMLHTTP` 连接 `107[.]189[.]19[.]48` 下载远控并自动感染接入的 U 盘与 Word 模板。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 `.vbs` 出现高比例 `<英文词><3位随机码>` 垃圾变量+碎片拼接 `adodb`+裸 IP HTTP 请求 100% 静态判黑；`HSDR` 阻断 `wscript.exe` 连接裸 IP 落地可执行体并篡改 Office `Normal.dotm`。
