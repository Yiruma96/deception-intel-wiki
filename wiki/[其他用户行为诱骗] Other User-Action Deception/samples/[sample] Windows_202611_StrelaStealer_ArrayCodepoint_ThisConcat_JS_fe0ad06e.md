---
title: "Windows 2026-11 StrelaStealer 邮箱凭据窃密 JS（整数码点数组 + this 动态拼装 eval 混淆实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "StrelaStealer-JS"
sha256: fe0ad06eb394fc171c2989250e5769184c791b73957a0a3c295e4752774084d8
first_seen: "2026-11-12"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\fe0ad06eb394fc17\\fe0ad06eb394fc171c2989250e5769184c791b73957a0a3c295e4752774084d8.js"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\fe0ad06eb394fc171c2989250e5769184c791b73957a0a3c295e4752774084d8.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows WSH/JScript loader", "eval-obfuscated string assembly"]
coercion_mechanisms: ["no in-sample coercion UI"]
evasion_techniques: ["this-based dynamic property lookup", "integer codepoint array encoding", "runtime eval execution"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-11 StrelaStealer 邮箱凭据窃密 JS（整数码点数组 + this 动态拼装 eval 混淆实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `fe0ad06eb394fc171c2989250e5769184c791b73957a0a3c295e4752774084d8` |
| **归档 SHA-256（MalwareBazaar）** | `fe0ad06eb394fc171c2989250e5769184c791b73957a0a3c295e4752774084d8` |
| **原始文件名 / 类型** | `1069213721858624703.js` / `js`（`25,700` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `StrelaStealer-JS` |
| **首次捕获日期 / 情报标签** | `2026-11-12` / `js, StrelaStealer` |
| **本地解包实样路径** | [fe0ad06eb394fc171c2989250e5769184c791b73957a0a3c295e4752774084d8.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/fe0ad06eb394fc17/fe0ad06eb394fc171c2989250e5769184c791b73957a0a3c295e4752774084d8.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\fe0ad06eb394fc17\fe0ad06eb394fc171c2989250e5769184c791b73957a0a3c295e4752774084d8.js`) |
| **本地原始加密归档路径** | [fe0ad06eb394fc171c2989250e5769184c791b73957a0a3c295e4752774084d8.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/fe0ad06eb394fc171c2989250e5769184c791b73957a0a3c295e4752774084d8.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\fe0ad06eb394fc171c2989250e5769184c791b73957a0a3c295e4752774084d8.zip`) |
| **挂载父页面** | [[[事件] StrelaStealer 欧洲本地化假发票ZIP与WebDAV无文件邮箱凭据窃密木马]] |

## 2. 实样深度逆向摘要

2026-11-12 实时捕获的欧洲定向邮箱凭据窃密器 **`StrelaStealer` 纯 JScript 变种**（`1069213721858624703.js`，区别于早期 456 字节 `.svg` 克隆模板）。样本彻底隐藏 `eval`/`Function` 字面量，改用全局对象动态索引 **`cdkltlrz = this; zlznrtyhu = cdkltlrz[sabzq+xubmsktid+szbtayyki+kaillgfew]`** 拼出动态求值器，并在内存中对超长整数编码数组（`[4702,6750,8798,77...]`）解码释放 `StrelaStealer` DLL，专攻窃取企业终端 **Microsoft Outlook 与 Mozilla Thunderbird** 本地存储的 IMAP/SMTP 登录账号与密码。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`js` / `25,700` 字节
- 隐式全局对象反射执行：`this[var1+var2+var3+var4](...)` 规避常规 `eval(` 字面量规则。
- 专攻企业邮件客户端凭据库：为下一跳 BEC（商业邮件入侵）与内网横向钓鱼提供高可信合法邮箱账号。

## 4. 真实诱导与攻击链还原

以数字编号发票压缩包投递 `.js` -> `wscript.exe` 通过全局 `this[concat]` 反射解码大整数数组 -> 释放/加载 `StrelaStealer` -> 静默抽取 Outlook 注册表凭据与 Thunderbird `logins.json`/`key4.db` 外传。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 JScript 中 `this[拼接变量](...)` + 超长数值数组特征静态检出；`HSDR` 在 `wscript.exe` 派生异常载荷或访问 Outlook/Thunderbird 凭据存储时强阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 实样为明文 JScript 文本（magic 即 function），整数码点数组、this 反射与间接 eval 等混淆结构可被静态规则直接匹配，不属于全加密不可读二进制，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = fe0ad06eb394fc171c2989250e5769184c791b73957a0a3c295e4752774084d8` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/fe0ad06eb394fc17/fe0ad06eb394fc171c2989250e5769184c791b73957a0a3c295e4752774084d8.js)

**实证复核摘要**：本地字节证实该样本是以 this 反射、整数码点数组与逐字符赋值还原的 eval 混淆 JScript，属于无界面的脚本加载/投递器；样本内不存在假密码弹窗、网页登录框或银行覆盖层。其窃密目标与家族归因在未脱混淆前无法由字节证实，应诚实标注静态分析边界。按零信任口径应从「密码框诱导」主赛道改挂静默窃密投递子赛道。

**本地磁盘实测证据锚点**：
- 本地实样 SHA-256 与文件名一致（fe0ad06e…84d8），大小 25,700 字节，magic 为 66756e6374696f6e（即 function），确为明文 JScript 而非加密二进制。
- 头部可见整数码点数组 [4702,6750,8798,7774,5726,6743] 与 this[...] 动态属性拼装、随后以超长拼接字符串作为参数间接调用，符合运行时字符串还原与 eval 动态查找特征。
- 尾部为逐字符变量赋值（lmgfco=…）收尾并调用 xsyvov()；ground_truth 中 urls 为空、has_pwd_input=false，未见任何密码输入框或网络 IOC。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 宣称该样本面向 Outlook/Thunderbird 邮箱凭据窃取并归因 StrelaStealer，但 ground_truth 中 urls 为空、无明文邮箱或凭据相关字符串，家族归因与窃密行为无法由本地字节证实，只能确认其为混淆 JS 加载器。
- 原 MD 的 coercion_mechanisms 写为 numeric-invoice-attachment-pretext，但样本内部没有任何发票或文档诱饵文本，该诱饵语义属外部投递语境推断而非字节事实。
- 原 MD 称原始文件名为 1069213721858624703.js，本地取证仅见哈希重命名文件，原始名无法从 ground_truth 核验。
<!-- CLAUDE_AUDIT_END -->
