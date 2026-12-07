---
type: sample-analysis
title: "Windows 2022-09 Dridex（首次入库顶级银行木马家族）采购单 Order 6405138602.vbs（Chr 拼接 wmic process call create 经 WmiPrvSE 脱链拉起 rundll32 GetXMLObject 实样）"
track: 其他用户行为诱骗
platform: Windows
family: "Dridex-WMICRundll32-VBS"
sha256: 859a131b0865317ebf58fe6aebfea8f1c930d087a365caa1c38286f4a2da05da
sample_date: "2022-09-13"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/859a131b0865317e/859a131b0865317ebf58fe6aebfea8f1c930d087a365caa1c38286f4a2da05da.vbs"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/859a131b0865317ebf58fe6aebfea8f1c930d087a365caa1c38286f4a2da05da.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["windows_wsh_vbs_dropper", "banking_trojan_loader"]
coercion_mechanisms: ["numbered_purchase_order_lure"]
evasion_techniques: ["chr_string_concatenation", "wmic_parent_pid_decoupling"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG：Chr 拼接可还原出 wmic/rundll32 明文命令，静态规则可命中。
- **落盘二进制精确校验**：`SHA-256 = 859a131b0865317ebf58fe6aebfea8f1c930d087a365caa1c38286f4a2da05da` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/859a131b0865317e/859a131b0865317ebf58fe6aebfea8f1c930d087a365caa1c38286f4a2da05da.vbs)

**实证复核摘要**：3.9 KB WSH/VBS 投递器，通过 Chr 拆分构造 wmic→rundll32 命令链并下载 ProgramData 载荷；全程无 UI，按无密码框投递器口径归入 silent_infostealer_dropper 子轨。

**本地磁盘实测证据锚点**：
- 脚本以 Chr() 与字符串碎片拼接出 `wmic process call create 'rundll32.exe C:\ProgramData\ynigger.bin GetXMLObject'`，经 WScript.Shell.Exec 借 WmiPrvSE 脱链执行
- 目标文件缺失时以 `GET` 方式发起网络请求下载落盘，成功后回调 rundll32 拉起 `GetXMLObject` 导出

**自查纠偏记录（较旧版报告修正项）**：
- 归类“密码框诱导”但样本无任何 UI 密码框，实为 Dridex 银行木马投递器，应改子轨
- ground_truth urls 为空，C2 下载地址仅隐含于脚本变量 UlQGiCImqoS 中
<!-- CLAUDE_AUDIT_END -->
