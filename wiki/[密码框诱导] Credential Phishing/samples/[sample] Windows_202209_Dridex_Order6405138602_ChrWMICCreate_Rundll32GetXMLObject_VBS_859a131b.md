---
type: sample-analysis
title: "Windows 2022-09 Dridex（首次入库顶级银行木马家族）采购单 Order 6405138602.vbs（Chr 拼接 wmic process call create 经 WmiPrvSE 脱链拉起 rundll32 GetXMLObject 实样）"
track: "密码框诱导"
platform: "Windows"
family: "Dridex-WMICRundll32-VBS"
sha256: "859a131b0865317ebf58fe6aebfea8f1c930d087a365caa1c38286f4a2da05da"
sample_date: "2022-09-13"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/859a131b0865317e/859a131b0865317ebf58fe6aebfea8f1c930d087a365caa1c38286f4a2da05da.vbs"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/859a131b0865317ebf58fe6aebfea8f1c930d087a365caa1c38286f4a2da05da.zip"
parent_page: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
attack_surface: ["Windows-WSH-VBScript-Dropper", "Windows-WMIC-ProcessTree-Decoupling", "Banking-Trojan-Loader"]
coercion_mechanisms: ["b2b-numbered-purchase-order-vbs-lure"]
evasion_techniques: ["chr-concatenated-wmic-process-call-create", "wmiprvse-parent-pid-spoofing-decoupling", "rundll32-custom-export-getxmlobject-bin"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2022-09 Dridex（首次入库顶级银行木马家族）采购单 Order 6405138602.vbs（Chr 拼接 wmic process call create 经 WmiPrvSE 脱链拉起 rundll32 GetXMLObject 实样）

> 归属主线：`密码框诱导` | 平台：`Windows` | 家族：`Dridex-WMICRundll32-VBS` | 关联事件页：[[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `859a131b0865317ebf58fe6aebfea8f1c930d087a365caa1c38286f4a2da05da` |
| **归档 SHA-256（MalwareBazaar）** | `859a131b0865317ebf58fe6aebfea8f1c930d087a365caa1c38286f4a2da05da` |
| **原始样本名 / 格式 / 体积** | `Order 6405138602.vbs` / `vbs` / `3,974` bytes |
| **捕获时间 / 家族标签** | `2022-09-13` / `Dridex` |
| **本地解压样本路径（永久留存）** | [859a131b0865317ebf58fe6aebfea8f1c930d087a365caa1c38286f4a2da05da.vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/859a131b0865317e/859a131b0865317ebf58fe6aebfea8f1c930d087a365caa1c38286f4a2da05da.vbs) |
| **本地原始加密归档（永久留存）** | [859a131b0865317ebf58fe6aebfea8f1c930d087a365caa1c38286f4a2da05da.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/859a131b0865317ebf58fe6aebfea8f1c930d087a365caa1c38286f4a2da05da.zip) |

## 2. 核心逆向发现与攻击手法剖析

补齐顶级金融银行木马与勒索前哨谱系的 **全库首例 `Dridex`（Evil Corp 旗舰银行凭据窃密与 WebInject 木马）实样 `Order 6405138602.vbs`**（3,932 字节）。样本将所有关键字通过 `Chr(...)` 与短字符串打散拼接为 **`wmic process call create "rundll32.exe C:\\ProgramData\...bin GetXMLObject"`** 并交由 `WScript.Shell` 执行：一方面借 `wmic` 让最终恶意 DLL 由系统服务进程 `WmiPrvSE.exe`（而非 `wscript.exe`）派生以切断父子进程链；另一方面将恶意 DLL 伪装为无害 `.bin` 后缀并经自定义导出函数 `GetXMLObject` 激活 `Dridex` 注入浏览器窃取企业网银凭据！

### 实测字节级取证证据
- `Chr()` 拼接 WMIC 脱链 + `rundll32` 伪 `.bin` 铁证：`Chr(119)&'mic'&' p'&'ro'&'ce'&'ss'&' c'&Chr(97)...` 还原为 `wmic process call create 'rundll32[.]exe C:\\ProgramData\*.bin GetXMLObject'`（3,932 字节）。

## 3. 端到端诱骗与执行链条

以采购订单号 `Order 6405138602.vbs` 诱骗企业财务双击 -> 拼接触发 `wmic process call create` -> 由 `WmiPrvSE.exe` 脱链执行 `rundll32 ...bin GetXMLObject` 注入 `Dridex` 窃取网银凭据。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 常量折叠还原 `.vbs` 内 `Chr()` 拼接串后 100% 命中 `wmic process call create` + `rundll32` 加载 `C:\ProgramData\*.bin`；`HSDR` 阻断 `WmiPrvSE.exe` 异常拉起 `rundll32.exe` 加载非 `.dll` 数据文件。
