---
title: "Windows 2026-09 Guildma（首次入库巴西四大银行覆盖木马）仿西班牙对外银行 BBVA 扩展 LNK BBVA-EXTENSION_UGTLKN.lnk（XOR-147 实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "Guildma-BBVA-Banker-LNK"
sha256: "ebb4e6d6e10600b6fa4e390548e63d53991623df26684078453c05f79797b727"
first_seen: "2026-09-24"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ebb4e6d6e10600b6\ebb4e6d6e10600b6fa4e390548e63d53991623df26684078453c05f79797b727.lnk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ebb4e6d6e10600b6fa4e390548e63d53991623df26684078453c05f79797b727.zip"
parent_page: "[事件] Bizarro 拉美欧洲70家银行全屏遮罩与比特币剪贴板劫持桌面木马.md"
attack_surface: ["Windows-LNK-PowerShell-Banker", "Desktop-Bank-Overlay-Credential-Phishing"]
coercion_mechanisms: ["bbva-bank-security-browser-extension-impersonation"]
evasion_techniques: ["single-byte-xor147-decimal-array-powershell", "hidden-window-two-stage-ps-exec"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-09 Guildma（首次入库巴西四大银行覆盖木马）仿西班牙对外银行 BBVA 扩展 LNK BBVA-EXTENSION_UGTLKN.lnk（XOR-147 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `ebb4e6d6e10600b6fa4e390548e63d53991623df26684078453c05f79797b727` |
| **归档 SHA-256（MalwareBazaar）** | `ebb4e6d6e10600b6fa4e390548e63d53991623df26684078453c05f79797b727` |
| **原始文件名 / 类型** | `BBVA-EXTENSION_UGTLKN.lnk` / `lnk`（`11,622` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `Guildma-BBVA-Banker-LNK` |
| **首次捕获日期 / 情报标签** | `2026-09-24` / `guildma, lnk` |
| **本地解包实样路径** | [ebb4e6d6e10600b6fa4e390548e63d53991623df26684078453c05f79797b727.lnk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/ebb4e6d6e10600b6/ebb4e6d6e10600b6fa4e390548e63d53991623df26684078453c05f79797b727.lnk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ebb4e6d6e10600b6\ebb4e6d6e10600b6fa4e390548e63d53991623df26684078453c05f79797b727.lnk`) |
| **本地原始加密归档路径** | [ebb4e6d6e10600b6fa4e390548e63d53991623df26684078453c05f79797b727.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/ebb4e6d6e10600b6fa4e390548e63d53991623df26684078453c05f79797b727.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ebb4e6d6e10600b6fa4e390548e63d53991623df26684078453c05f79797b727.zip`) |
| **挂载父页面** | [[[事件] Bizarro 拉美欧洲70家银行全屏遮罩与比特币剪贴板劫持桌面木马]] |

## 2. 实样深度逆向摘要

2026-09-24 实时捕获的 **全库首例拉美顶级银行覆盖木马 `Guildma`（Astaroth）** 实样 **`BBVA-EXTENSION_UGTLKN.lnk`**（11.6 KB）。文件名精准冒充西班牙及拉美巨头银行 **BBVA（西班牙对外银行）网银安全扩展插件**，内部命令行以隐藏 PowerShell 对十进制字节数组执行单字节 **XOR-147（`$k=147;$p='183,214,225,...'`）** 实时解码（首段即解出 `$ErrorActionPreference='Stop'...`），继而拉起 `& powershell -nop -ep bypass -w h -f $vc` 部署 `Guildma` 实施桌面银行界面覆盖与鼠标键盘劫持！

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`lnk` / `11,622` 字节
- **文件头魔数**：`0x4c000000`
- 银行安全插件精准冒充 + XOR-147 解码实证：`BBVA-EXTENSION_UGTLKN.lnk` 内嵌 `-w h -nop -c "$k=147;$p='183,214,225,225,252...'"`（`183^147='$'`, `214^147='E'`, `225^147='r'`）。

## 4. 真实诱导与攻击链还原

冒充 BBVA 银行要求企业网银用户安装“新版安全插件 `BBVA-EXTENSION`” -> 诱骗双击 `.lnk` -> 隐藏 PowerShell 异或 147 解码启动二阶段脚本 -> 植入 `Guildma` 弹出假 BBVA 令牌窗窃取账户资金。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对银行名命名 `.lnk` 调用隐藏 PowerShell 含整数数组 `-bxor` 解码 100% 静态判黑；`HSDR` 与 `page-tagger` 阻断后续桌面网银覆盖窗口。
