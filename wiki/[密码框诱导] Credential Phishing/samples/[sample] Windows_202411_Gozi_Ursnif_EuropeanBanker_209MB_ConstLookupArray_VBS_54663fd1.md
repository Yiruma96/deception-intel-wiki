---
title: "Windows 2024-11 Gozi/Ursnif（首次入库欧洲经典网银注入木马）2.09 MB 常量符号查表数组 VBS 实样"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "Gozi-Ursnif-Banker-VBS"
sha256: "54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7"
first_seen: "2024-11-26"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\54663fd1d1312b20\54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7.vbs"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7.zip"
parent_page: "[事件] Bizarro 拉美欧洲70家银行全屏遮罩与比特币剪贴板劫持桌面木马.md"
attack_surface: ["Windows-WSH-VBScript-Banker", "Browser-WebInject-Banking-Phishing"]
coercion_mechanisms: ["numeric-financial-statement-vbs-lure"]
evasion_techniques: ["209mb-symbolic-const-array-character-lookup", "mixed-case-const-table-obfuscation"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2024-11 Gozi/Ursnif（首次入库欧洲经典网银注入木马）2.09 MB 常量符号查表数组 VBS 实样

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7` |
| **归档 SHA-256（MalwareBazaar）** | `54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7` |
| **原始文件名 / 类型** | `36599208287637_182387937827.vbs` / `vbs`（`2,097,979` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `Gozi-Ursnif-Banker-VBS` |
| **首次捕获日期 / 情报标签** | `2024-11-26` / `Gozi, vbs` |
| **本地解包实样路径** | [54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7.vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/54663fd1d1312b20/54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7.vbs) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\54663fd1d1312b20\54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7.vbs`) |
| **本地原始加密归档路径** | [54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\54663fd1d1312b20fb9ac3015ccf77ef094069c5719f5e0cdd71e8243a97a4c7.zip`) |
| **挂载父页面** | [[[事件] Bizarro 拉美欧洲70家银行全屏遮罩与比特币剪贴板劫持桌面木马]] |

## 2. 实样深度逆向摘要

2024-11-26 捕获的 **全库首例欧洲经典浏览器 WebInject 银行木马 `Gozi / Ursnif`（ISFB）** 2.09 MB 高度特化 VBS 加载器（`36599208287637_182387937827.vbs`）。脚本不存放明文数字数组，而是先将数十万个字节编码为两字符符号数组 `ZatWDYVMlX=array(r5,G2,E1,R9,X,...)`，再在 2.09 MB 文件末尾通过大小写随机化的常量映射表（`COnst Y8=231:COnST a7=113:CoNst n2=107...`）反查解密并释放 `Gozi/Ursnif` DLL 注入主流浏览器钩取网银 HTTPS 登录表单与交易字段。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`vbs` / `2,097,979` 字节
- **文件头魔数**：`0x5a617457`
- 2.09 MB 符号数组 + 尾部随机大小写常量表查表反混淆结构，经典欧洲银行木马 `Gozi/Ursnif` 投递指纹。

## 4. 真实诱导与攻击链还原

以财务编号附件诱骗双击 `.vbs` -> 2.09 MB 常量查表还原二阶段载荷 -> 注入浏览器进程对欧洲主流网银实施内存级 WebInject 表单窃密。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 MB 级 `.vbs` 含超大 `array(a1,b2,...)` + 尾部成批 `Const xx=NNN` 查表模式静态判黑；`HSDR` 拦截 `wscript.exe` 派生加载器向浏览器进程执行内存注入。
