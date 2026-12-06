---
title: "Windows DarkGate 127KB 畸形双扩展快捷方式 3333.png.lnk（PDF Viewer 伪装 + 大体量载荷拼接实样）"
type: sample_analysis
track: "密码框诱导"
platform: "Windows"
family: "DarkGate"
sha256: "b8a1bbd67a97c7be7c3bedcd6cca79840c836b89f647aa47de8b8aa19c24965c"
first_seen: "2024-12-15"
source_pool: "live_malwarebazaar"
parent_event: "[事件] Vidar Stealer 330MB膨胀ISO、TikTok盗版视频与Telegram死信箱C2.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b8a1bbd67a97c7be\b8a1bbd67a97c7be7c3bedcd6cca79840c836b89f647aa47de8b8aa19c24965c.lnk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b8a1bbd67a97c7be7c3bedcd6cca79840c836b89f647aa47de8b8aa19c24965c.zip"
attack_surface: ["Windows-LNK-Cmd-Loader", "Windows-DoubleExtension-Masquerade"]
coercion_mechanisms: ["fake-png-and-pdf-viewer-lure"]
evasion_techniques: ["127kb-padded-lnk-file", "png-lnk-double-extension", "pdf-viewer-description-spoof"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows DarkGate 127KB 畸形双扩展快捷方式 3333.png.lnk（PDF Viewer 伪装 + 大体量载荷拼接实样）

> **实测定位**：Wave 41 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `b8a1bbd67a97c7be7c3bedcd6cca79840c836b89f647aa47de8b8aa19c24965c` |
| **原始交付文件名 / 归档** | `3333.png.lnk.d` |
| **归属家族 / 赛道** | `DarkGate` / **密码框诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2024-12-15`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `127,644` 字节 |
| **本地落盘路径（永久留存）** | [b8a1bbd67a97c7be7c3bedcd6cca79840c836b89f647aa47de8b8aa19c24965c.lnk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b8a1bbd67a97c7be/b8a1bbd67a97c7be7c3bedcd6cca79840c836b89f647aa47de8b8aa19c24965c.lnk) |
| **本地归档路径** | [b8a1bbd67a97c7be7c3bedcd6cca79840c836b89f647aa47de8b8aa19c24965c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/b8a1bbd67a97c7be7c3bedcd6cca79840c836b89f647aa47de8b8aa19c24965c.zip) |
| **父级事件档案** | [[[事件] Vidar Stealer 330MB膨胀ISO、TikTok盗版视频与Telegram死信箱C2]] |

## 2. 核心发现摘要

127.6 KB 大体量 **`DarkGate`** 快捷方式实样 `3333.png.lnk`（`b8a1bbd6`，关联 C2 `154[.]216[.]16[.]83` / `2[.]58[.]56[.]243`）。常规 Windows `.lnk` 仅 1–3 KB，本样本通过尾部填充与载荷附加膨胀至 **127 KB**，表面文件名冒充图片 `3333.png`，内部注释却伪装成 `PDF Viewer`，实际目标直指 `C:\Windows\System32\cmd.exe` 拉起二阶段 `DarkGate` 窃密与远控链。

## 3. 逆向与静态结构实证

- 体量与身份双重异常：127,644 字节巨型 `.lnk`（约为正常快捷方式的 80 倍），文件名仿 `.png` 图片、内部字符串却填 `PDF Viewer`，指向 `Windows\System32\cmd.exe`，构成强矛盾指纹。
- 关联 `DarkGate` 活跃 C2 `154[.]216[.]16[.]83` 与 `2[.]58[.]56[.]243`。

## 4. 完整诱导与攻击链还原

经协作聊天或钓鱼邮件投递伪装图片的 `3333.png.lnk` -> 受害者双击触发 `cmd.exe` -> 拉取并运行 `DarkGate` AutoIt/PE 载荷窃取浏览器凭据、键盘输入与企业会话。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-LNK-Cmd-Loader`, `Windows-DoubleExtension-Masquerade`
- **诱导心理机制**：`fake-png-and-pdf-viewer-lure`
- **对抗逃逸特征**：`127kb-padded-lnk-file`, `png-lnk-double-extension`, `pdf-viewer-description-spoof`
- **分层落地判定**：`SG` 针对 `>20 KB` 异常膨胀 `.lnk` 叠加 `.png.lnk` 双扩展名且指向 `cmd.exe` 直接判黑；`HSDR` 阻断 `explorer.exe` 借快捷方式派生 `cmd.exe` 外联裸 IP 拉取 AutoIt 载荷。
