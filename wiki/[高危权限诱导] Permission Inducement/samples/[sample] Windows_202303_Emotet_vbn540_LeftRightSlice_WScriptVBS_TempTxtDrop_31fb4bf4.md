---
type: sample-analysis
title: "Windows 2023-03 Emotet（首次入库全球头号僵尸网络家族）切片混淆脚本 vbn540.vbs（89 KB Left/Right 拼接 wscript.exe //E:vbscript + GetSpecialFolder(51-7*7) 释放实样）"
track: "高危权限诱导"
platform: "Windows"
family: "Emotet-SliceDropper-VBS"
sha256: "31fb4bf411dcd7fcb860bdb1db26859290b047b39b94638a7d4fd2a46d323e98"
sample_date: "2023-03-23"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/31fb4bf411dcd7fc/31fb4bf411dcd7fcb860bdb1db26859290b047b39b94638a7d4fd2a46d323e98.vbs"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/31fb4bf411dcd7fcb860bdb1db26859290b047b39b94638a7d4fd2a46d323e98.zip"
parent_page: "[事件] Bumblebee假语音留言Voicemail与OneDrive宏文档及LNK卷土重来加载链.md"
attack_surface: ["Windows-WSH-VBScript-Dropper", "Botnet-Loader-Delivery"]
coercion_mechanisms: ["hijacked-email-thread-invoice-vbs-attachment-lure"]
evasion_techniques: ["left-right-substring-wscript-engine-flag-assembly", "arithmetic-obfuscated-getspecialfolder-temp-txt-exec"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2023-03 Emotet（首次入库全球头号僵尸网络家族）切片混淆脚本 vbn540.vbs（89 KB Left/Right 拼接 wscript.exe //E:vbscript + GetSpecialFolder(51-7*7) 释放实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`Emotet-SliceDropper-VBS` | 关联事件页：[[[事件] Bumblebee假语音留言Voicemail与OneDrive宏文档及LNK卷土重来加载链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `31fb4bf411dcd7fcb860bdb1db26859290b047b39b94638a7d4fd2a46d323e98` |
| **归档 SHA-256（MalwareBazaar）** | `31fb4bf411dcd7fcb860bdb1db26859290b047b39b94638a7d4fd2a46d323e98` |
| **原始样本名 / 格式 / 体积** | `vbn540.vbs` / `vbs` / `91,102` bytes |
| **捕获时间 / 家族标签** | `2023-03-23` / `Emotet` |
| **本地解压样本路径（永久留存）** | [31fb4bf411dcd7fcb860bdb1db26859290b047b39b94638a7d4fd2a46d323e98.vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/31fb4bf411dcd7fc/31fb4bf411dcd7fcb860bdb1db26859290b047b39b94638a7d4fd2a46d323e98.vbs) |
| **本地原始加密归档（永久留存）** | [31fb4bf411dcd7fcb860bdb1db26859290b047b39b94638a7d4fd2a46d323e98.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/31fb4bf411dcd7fcb860bdb1db26859290b047b39b94638a7d4fd2a46d323e98.zip) |

## 2. 核心逆向发现与攻击手法剖析

补齐全球史上最具破坏力僵尸网络谱系的 **全库首例 `Emotet`（Epoch 4/5 邮件线程劫持主力）实样 `vbn540.vbs`**（89.9 KB）。样本以经典的 `left(...,5) + right(...,5)` 切片算法在海量垃圾插值中拼出 **`wscript.exe //E:vbscript`**，用算术表达式 `GetSpecialFolder(51 - 7 * 7)`（即 `2` = `%TEMP%`）结合 `StrReverse(gettempname)` 生成随机伪 `.txt` 脚本落盘，再显式指定 `//E:vbscript` 引擎强制把 `.txt` 当脚本执行，拉取 `Emotet` 核心 DLL 接入勒索软件与凭据窃密生态。

### 实测字节级取证证据
- 切片拼装 + `//E:vbscript` 强制执行伪 `.txt` 铁证：`left('wscri...pt.ex',5)+right(...,5)+'e //E:vbscript'`、`GetSpecialFolder(51 - 7 * 7)` + `StrReverse(gettempname) + '.txt'`（89,904 字节）。

## 3. 端到端诱骗与执行链条

邮件回复链劫持投递加密 ZIP 内含 `vbn540.vbs` -> 释放伪装 `.txt` 至 `%TEMP%` -> 经 `wscript.exe //E:vbscript` 强制运行伪 `.txt` -> 下载并注入 `Emotet` DLL 窃取全企业通讯录与邮件继续蠕虫式扩散。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 `.vbs` 拼接 `//E:vbscript` 执行 `%TEMP%\*.txt` 100% 静态判黑；`HSDR` 阻断 `wscript.exe` 携带 `//E:vbscript` 标志执行 `.txt` 文件并外连下载 DLL。
