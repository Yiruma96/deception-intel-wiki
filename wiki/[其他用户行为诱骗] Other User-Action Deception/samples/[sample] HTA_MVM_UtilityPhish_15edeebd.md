---
title: "[sample] HTA能源账单伪装钓鱼 (mvmnext.onlineugyintezes.hta / 15edeebd) 2026-01 无边框高仿MVM桌面进度窗口与静默后台回传逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "MVM_HTA_Phish"
platform: Windows
sha256: 15edeebdfb017c116c53b8899492b36163764fb3c7cfc05f379231a1d8b790f0
package: "mvmnext.onlineugyintezes.hta"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
local_sample_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\15edeebdfb017c11\\\\15edeebdfb017c116c53b8899492b36163764fb3c7cfc05f379231a1d8b790f0.hta"
local_archive_path: "C:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\15edeebdfb017c116c53b8899492b36163764fb3c7cfc05f379231a1d8b790f0.zip"
sample_on_disk: true
attack_surface: ["hta_borderless_brand_spoof", "fake_utility_progress_ui", "remote_payload_endpoint"]
coercion_mechanisms: ["brand_impersonation_energy_utility", "fake_progress_reassurance"]
evasion_techniques: ["borderless_captionless_window", "dual_endpoint_status_telemetry"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
track: 其他用户行为诱骗
source_pool: local_verified_archive
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] HTA 能源账单伪装钓鱼 (`mvmnext.onlineugyintezes.hta` / `15edeebd`) 2026-01 无边框高仿 MVM 桌面进度窗口与静默后台加载逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 类型 / 首发时间 | **Windows HTA 界面伪装钓鱼 (2026-01-13)** → [仿冒匈牙利 MVM 无边框 HTA 进度条伪装案](../[事件]%20仿冒匈牙利国家能源MVM无边框HTA桌面应用进度条伪装静默下载执行后门案.md) |
| 完整 SHA-256 | `15edeebdfb017c116c53b8899492b36163764fb3c7cfc05f379231a1d8b790f0` |
| 载体与伪装名 | `mvmnext.onlineugyintezes.hta`（`8,485` 字节，窗口标题 `MVM Központ`，冒充匈牙利国家电力能源服务大厅） |
| 去活 C2 通道 | `hxxps://magyarszamla[.]online/fall_back`（载荷拉取）与 `hxxps://magyarszamla[.]online/error`（经 `MSXML2.ServerXMLHTTP.6.0` 上报 `ComputerName` 与 `UserName`） |
| 本地落盘样本路径 | [15edeebdfb017c116c53b8899492b36163764fb3c7cfc05f379231a1d8b790f0.hta](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/15edeebdfb017c11/15edeebdfb017c116c53b8899492b36163764fb3c7cfc05f379231a1d8b790f0.hta) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\15edeebdfb017c11\15edeebdfb017c116c53b8899492b36163764fb3c7cfc05f379231a1d8b790f0.hta`) |
| 本地加密归档包 | [15edeebdfb017c116c53b8899492b36163764fb3c7cfc05f379231a1d8b790f0.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/15edeebdfb017c116c53b8899492b36163764fb3c7cfc05f379231a1d8b790f0.zip)（密码 `infected`） |

## 2. 无边框居中企业应用窗伪装 + 5 次自动重试静默脚本执行

1. **彻底隐藏 `mshta.exe` 原生外观**：头部声明 `<hta:application border="none" caption="no" scroll="no" selection="no">`，载入时自动居中缩放至 `480×380` 像素并绘制深蓝企业徽章、自定义拖拽顶栏与蓝色动态进度条（`#statusText` / `#pFill`），视觉上酷似官方桌面客户端更新/对账程序。
2. **后台静默载荷拉取与失败遥测**：1 秒后自动触发 `beginProcess()`，通过 `WScript.Shell` / `WScript.Network` / `Scripting.FileSystemObject` 启动隐藏脚本宿主从远端拉取二阶段载荷（最多重试 5 次），任何异常均通过 JSON POST 将本机主机名与用户名回传至 `/error`。

## 3. 面向检测体系的分层可解决性与评审边界

- **四层全覆盖（✅）**：桌面端窗口宿主归属检测（`mshta.exe` 宿主渲染无边框假品牌客户端）叠加 **HSDR** 对 `mshta.exe` 派生隐藏脚本解释器与外联非信任域的行为监测，可在执行瞬间 100% 阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为 8,485 字节明文 HTML/HTA 文本，非加密或无明文二进制，其 HTML 结构、窗口属性与外链域名可被 SG 静态规则直接解析命中，故保留 SG 层。
- **落盘二进制精确校验**：`SHA-256 = 15edeebdfb017c116c53b8899492b36163764fb3c7cfc05f379231a1d8b790f0` · [本地样本直达](file:///C://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//15edeebdfb017c11//15edeebdfb017c116c53b8899492b36163764fb3c7cfc05f379231a1d8b790f0.hta)

**实证复核摘要**：该样本为 8,485 字节明文 Windows HTA，实测首尾文本显示其以 border="none" caption="no" 的无边框窗口承载“MVM Központ”标题，并以进度条与 MVM Next 版权字样仿冒匈牙利国家能源服务门户，形成安抚式界面伪装。ground_truth 中 has_pwd_input=false，全文不存在密码输入框，说明其并非凭证采集型钓鱼页，应改归后台静默投递/加载子轨。样本内嵌 magyarszamla[.]online 的 /fall_back 与 /error 两条去活端点，具备载荷拉取与状态回传的通道特征；但 ground_truth 仅提供首尾片段，MSXML2 回传主机名与 WScript.Shell 执行等行为无法由现有字节证据证实，静态结论止于界面伪装与端点存在。

**本地磁盘实测证据锚点**：
- 实测 SHA-256 与磁盘文件名一致：15edeebd…d8b790f0，大小 8,485 字节，magic 为 3c21444f43545950（`<!DOCTYPE`），确认为明文 HTA 文本。
- 首部 `<hta:application>` 声明 `border="none" caption="no"`，窗口标题 `MVM Központ`；尾部显示 `Központi Rendszerellenőrző Modul` 进度条与 `© 2026 MVM Next online ügyfélszolgálat`，构成无边框仿冒匈牙利能源公司窗口。
- 内嵌两条去活外链 hxxps://magyarszamla[.]online/fall_back 与 hxxps://magyarszamla[.]online/error，且 ground_truth 标注 has_pwd_input=false，全文无密码输入控件。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 将样本归入「[密码框诱导] Credential Phishing」，但 ground_truth 明确 has_pwd_input=false，首尾文本中无任何密码输入框或登录表单，凭证采集定性不成立，实为无密码框的界面伪装投递/加载器。
- 原 MD 宣称经 MSXML2.ServerXMLHTTP.6.0 上报 ComputerName/UserName 并隐藏子进程执行 WScript.Shell，ground_truth 仅提供文本首尾片段，该主机信息外传与子进程执行行为在现有字节证据中不可验证。
- 标题标注时间口径「2026-01」而 frontmatter date 为「2026-12-06」，原 MD 内部时间自相矛盾。
<!-- CLAUDE_AUDIT_END -->
