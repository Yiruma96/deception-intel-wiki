---
title: "Windows 2026-11 Arechclient2（SectopRAT）货运经纪协议 Broker-Carrier Agreement.vbs（动态取模状态机 + ChrW 逆序拼装实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "Arechclient2-SectopRAT-VBS"
sha256: a1f020b9708cb37c8e084e24dacc11f5bd42ef4ffdd25724ed9057dfb8879f54
first_seen: "2026-11-05"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a1f020b9708cb37c\\a1f020b9708cb37c8e084e24dacc11f5bd42ef4ffdd25724ed9057dfb8879f54.vbs"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\a1f020b9708cb37c8e084e24dacc11f5bd42ef4ffdd25724ed9057dfb8879f54.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-WSH-VBScript-Dropper", "ChrW-Arithmetic-String-Decoder"]
coercion_mechanisms: ["unverified-freight-agreement-document-lure"]
evasion_techniques: ["invtool-bundle-header-obfuscation", "mod3-arithmetic-state-machine", "conditional-reverse-chrw-decoder"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-11 Arechclient2（SectopRAT）货运经纪协议 Broker-Carrier Agreement.vbs（动态取模状态机 + ChrW 逆序拼装实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `a1f020b9708cb37c8e084e24dacc11f5bd42ef4ffdd25724ed9057dfb8879f54` |
| **归档 SHA-256（MalwareBazaar）** | `a1f020b9708cb37c8e084e24dacc11f5bd42ef4ffdd25724ed9057dfb8879f54` |
| **原始文件名 / 类型** | `Broker-Carrier Agreement.vbs` / `vbs`（`31,305` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `Arechclient2-SectopRAT-VBS` |
| **首次捕获日期 / 情报标签** | `2026-11-05` / `31-77-168-93, 85-120-253-85, Arechclient2, NetSupport, SectopRAT, vbs` |
| **本地解包实样路径** | [a1f020b9708cb37c8e084e24dacc11f5bd42ef4ffdd25724ed9057dfb8879f54.vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a1f020b9708cb37c/a1f020b9708cb37c8e084e24dacc11f5bd42ef4ffdd25724ed9057dfb8879f54.vbs) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a1f020b9708cb37c\a1f020b9708cb37c8e084e24dacc11f5bd42ef4ffdd25724ed9057dfb8879f54.vbs`) |
| **本地原始加密归档路径** | [a1f020b9708cb37c8e084e24dacc11f5bd42ef4ffdd25724ed9057dfb8879f54.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a1f020b9708cb37c8e084e24dacc11f5bd42ef4ffdd25724ed9057dfb8879f54.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a1f020b9708cb37c8e084e24dacc11f5bd42ef4ffdd25724ed9057dfb8879f54.zip`) |
| **挂载父页面** | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 实样深度逆向摘要

2026-11-05 实时捕获的精准瞄准北美物流与货运经纪行业的 **`Arechclient2`（SectopRAT）** 实样 **`Broker-Carrier Agreement.vbs`**（31.3 KB）。脚本头部带有自动化构建器指纹 `' bundle id f66605ca / ' rev f5cd-dfc5 (invtool)`，采用随机大小写 `SELECT case ... Mod 3` 算术花指令与正逆向交替拼接的 `ChrW()` 字符串解密函数（`IF sv_l_d0uiy = 1 Then s = ChrW(x) & s Else s = s & ChrW(x)`），释放以隐藏桌面（HVNC）窃取货运调度平台账号与浏览器凭据著称的 `SectopRAT`。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`vbs` / `31,305` 字节
- 货运物流垂类精准社工：`Broker-Carrier Agreement.vbs` 针对货运调度员（常需签署承运协议）植入 `Arechclient2` 盗取货运交易平台凭据实施货物盗窃（Cargo Theft）。
- 定制构建器指纹与双向 `ChrW` 解码：`invtool` 标记 + `Mod 3` 垃圾分支 + 双向字符串拼接规避常规静态特征。

## 4. 真实诱导与攻击链还原

冒充货主/经纪商发送“承运人协议”压缩包 -> 调度员双击 `.vbs` -> 经双向 `ChrW()` 解码启动 PowerShell 内存加载 `Arechclient2` -> 开启隐藏二次桌面直接以受害者本机浏览器 Cookie 劫持货运与银行账户。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对业务合同命名 `.vbs` 含高密 `Mod`/`Xor` 花指令 + `ChrW()` 双向动态拼接静态判黑；`HSDR` 阻断 `wscript.exe` 注入远程线程或创建隐藏桌面（`CreateDesktop`）。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 该样本是明文 VBS 解码器骨架，invtool 伪造构建头与取模算术特征可被静态文本扫描提取，SG 层适用。
- **落盘二进制精确校验**：`SHA-256 = a1f020b9708cb37c8e084e24dacc11f5bd42ef4ffdd25724ed9057dfb8879f54` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a1f020b9708cb37c/a1f020b9708cb37c8e084e24dacc11f5bd42ef4ffdd25724ed9057dfb8879f54.vbs)

**实证复核摘要**：该样本为 31,305 字节的明文混淆 VBS 解码器：以伪造的 invtool 构建头（bundle id f66605ca / rev f5cd-dfc5）包装，正文通过 Mod 3 三态取模算术状态机与按标志位条件正/逆序拼接的 ChrW 解码器逐步还原载荷。实测 urls 为空、无密码输入框，静态仅可见解码器骨架，无法直接观测 SectopRAT 的隐藏桌面窃密行为。家族归属及原 MD 所列 IP/NetSupport 情报均为外部标签，需动态复现方可采信。

**本地磁盘实测证据锚点**：
- 磁盘实样为 31,305 字节 VBS（SHA-256 a1f020b9…79f54），头部以 ' bundle id f66605ca ' rev f5cd-dfc5 (invtool) 伪造构建版本注释伪装。
- 头部以 SELECT case … Mod 3 三态取模分支对 16 位整数执行加 22133、异或 52528、乘 3 等算术运算，构成动态状态机混淆。
- 尾部依据 sv_l_d0uiy 标志位条件执行 chrW(QkSB___H6_do) 前置或后置拼接，实现正/逆序 ChrW 字符解码；ground_truth 记录 urls 为空、无密码输入框。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 情报标签列出 IP 31-77-168-93、85-120-253-85 与 NetSupport，但 ground_truth 中 urls 为空，头尾片段未见任何 IP、域名或 C2 明文，相关 IOC 无法由实测字节验证。
- 原 MD 称存在 HiddenDesktop 凭据窃取行为，属行为层推断；实测仅见解码器骨架，无隐藏桌面 API 或浏览器凭据路径明文。
- family 字段的 Arechclient2/SectopRAT 归属无法由头尾片段直接证实，仅 invtool 伪造构建头与混淆结构可验证；原始文件名 Broker-Carrier Agreement.vbs 在磁盘取证中仅为哈希命名。
<!-- CLAUDE_AUDIT_END -->
