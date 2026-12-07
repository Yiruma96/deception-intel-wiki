---
title: "[sample] WinBAT_AzaleaRAT_2026Dec_TryCloudflareAdobeCredUISideload_1a87bd59（2026-12-03 AzaleaRAT双源落盘脚本t.bat：TryCloudflare与裸IP双兜底下载Adobe白文件adobe_licensing_wf.exe侧加载credui.dll）"
category: 高危权限诱导
platform: Windows
family: AzaleaRAT
sha256: 1a87bd5904bf9321c7a8ebe076bf6894decf554c9f31dc83662e49572e9bb6da
archive_sha256: 62c1bf959bffad02d0fd96337f7c2d10f836d440eba85057182553ff970a2234
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\1a87bd5904bf9321\\1a87bd5904bf9321c7a8ebe076bf6894decf554c9f31dc83662e49572e9bb6da.bat"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\1a87bd5904bf9321c7a8ebe076bf6894decf554c9f31dc83662e49572e9bb6da.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["windows_dll_sideloading", "trycloudflare_tunnel_abuse", "temp_staging_execution"]
coercion_mechanisms: ["adobe_brand_binary_camouflage", "silent_no_ui_execution"]
evasion_techniques: ["trycloudflare_plus_raw_ip_fallback", "randomized_temp_directory_staging", "legitimate_binary_dll_sideload"]
solvable_layers: ["SG", "HSDR"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-33
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] WinBAT_AzaleaRAT_2026Dec_TryCloudflareAdobeCredUISideload_1a87bd59（2026-12-03 AzaleaRAT双源落盘脚本t.bat：TryCloudflare与裸IP双兜底下载Adobe白文件adobe_licensing_wf.exe侧加载credui.dll）

> **一句话画像**：**2026-12-03** 最新捕获的 **`AzaleaRAT`** 精简 872 字节加载脚本 `t.bat`：在 `%LOCALAPPDATA%\Temp\hh<RANDOM>` 目录中采用 **TryCloudflare 云隧道（`price-yea-doctors-oxygen[.]trycloudflare[.]com`）+ 裸 IP 端口（`170[.]75[.]167[.]18:28999`）双源冗余容灾**，同步拉取微软/Adobe 合法签名白文件 **`adobe_licensing_wf.exe`** 与同名恶意 **`credui.dll`** 实施经典白利用 DLL 侧加载驻留远控。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `1a87bd5904bf9321c7a8ebe076bf6894decf554c9f31dc83662e49572e9bb6da` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/BAT` / `AzaleaRAT` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `t.bat` / `2026-12-03` / `872` 字节 |
| 文件形态 / 静态特征命中 | `bat` / `curl, cloudflare` |
| 外联与阶段 URL（已去活） | `hxxp://170[.]75[.]167[.]18:28999/BUILD_061df299b0[.]bat; hxxp://170[.]75[.]167[.]18:28999/adobe_licensing_wf[.]exe; hxxp://170[.]75[.]167[.]18:28999/credui[.]dll` |
| 本地解包实体路径 | [1a87bd5904bf9321c7a8ebe076bf6894decf554c9f31dc83662e49572e9bb6da.bat](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1a87bd5904bf9321/1a87bd5904bf9321c7a8ebe076bf6894decf554c9f31dc83662e49572e9bb6da.bat) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1a87bd5904bf9321\1a87bd5904bf9321c7a8ebe076bf6894decf554c9f31dc83662e49572e9bb6da.bat`) |
| 本地加密归档包（密码 `infected`） | [1a87bd5904bf9321c7a8ebe076bf6894decf554c9f31dc83662e49572e9bb6da.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/1a87bd5904bf9321c7a8ebe076bf6894decf554c9f31dc83662e49572e9bb6da.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\1a87bd5904bf9321c7a8ebe076bf6894decf554c9f31dc83662e49572e9bb6da.zip`) |
| 挂载主事件档案 | [[[事件] 滥用TryCloudflare云隧道与WebDAV挂载酷似本地下载目录的假PDF快捷方式投递远控]] |

## 2. 实际攻击手法与静态逆向实证

- **合法 Adobe 授权进程 + 系统凭据界面同名 `credui.dll` 侧加载**：借助真实签名 `adobe_licensing_wf.exe` 在用户临时目录加载伪造 `credui.dll`，绕过进程签名白名单并极具迷惑性。
- **Cloudflare 免费隧道防下架 + 裸 IP 备援**：即便临时 `trycloudflare.com` 域名被封仍可无缝回落至 `170[.]75[.]167[.]18:28999`。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_dll_sideloading_adobe_credui, trycloudflare_quick_tunnel_abuse`
  - 诱导/胁迫机制：`temp_folder_signed_adobe_binary_execution_camouflage`
  - 规避与对抗特征：`trycloudflare_plus_raw_ip_dual_fallback_c2, legitimate_adobe_licensing_wf_exe_credui_dll_sideload, randomized_localappdata_temp_staging`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接检出批处理脚本经 `curl` 从 `trycloudflare.com` 与裸 IP 高位端口下载 `adobe_licensing_wf.exe` + `credui.dll` 侧加载组合。
  - **HSDR（高敏行为识别）**：实时阻断非 `Program Files` 合法安装路径（如 `%LOCALAPPDATA%\Temp\`）运行的 Adobe 签名进程加载非系统目录未签名 `credui.dll`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 872 字节 BAT 为完全明文脚本，双源下载、DLL 侧加载与二级批处理执行链的行为字符串均可直读，SG 静态层可稳定覆盖，故保留。
- **落盘二进制精确校验**：`SHA-256 = 1a87bd5904bf9321c7a8ebe076bf6894decf554c9f31dc83662e49572e9bb6da` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1a87bd5904bf9321/1a87bd5904bf9321c7a8ebe076bf6894decf554c9f31dc83662e49572e9bb6da.bat)

**实证复核摘要**：本地实测 872 字节为纯明文 BAT 投放器：其经 TryCloudflare 快速隧道与裸 IP 双源 curl 拉取 adobe_licensing_wf[.]exe 与 credui[.]dll，在随机化的 %LOCALAPPDATA%\Temp 目录中静默启动宿主程序实施 DLL 侧加载，并二次下载 BUILD_061df299b0[.]bat 作为 p[.]dat 执行。全文不存在任何假密码弹窗、网页登录框或权限授予诱导 UI，「credui」仅为被侧加载 DLL 的文件名伪装，故应从[高危权限诱导]改判为静默 RAT 投递加载子赛道。静态边界：被投递的 exe/dll 未随样本落盘，其签名与恶意性、以及原报告 AzaleaRAT 家族归属均无法由 ground_truth 证实，本次仅能确认脚本层面的下载—侧加载—二级执行链。

**本地磁盘实测证据锚点**：
- 实样 872 字节、magic 为 `406563686f206f66`（即 @echo of 开头），actual_sha256 与落盘文件名 `1a87bd59…bb6da` 完全一致，确认为纯明文 BAT 脚本。
- 脚本在 `%LOCALAPPDATA%\Temp\hh<RANDOM>\t` 随机目录内以 `curl -sf -m 45` 双源（hxxps://price-yea-doctors-oxygen[.]trycloudflare[.]com 与 hxxp://170[.]75[.]167[.]18:28999）下载 adobe_licensing_wf[.]exe、credui[.]dll，并以 `start /b` 静默启动宿主程序构成 DLL 侧加载。
- 同一脚本继续拉取 BUILD_061df299b0[.]bat 存为 p[.]dat，再以 cmd /c 将 TEMP/TMP 重定向至 t 子目录后 call 执行，完成第二级静默投递。

**自查纠偏记录（较旧版报告修正项）**：
- MD 表格「外联与阶段 URL」仅列 3 条裸 IP 地址（170[.]75[.]167[.]18:28999），遗漏 ground_truth 中同路径的 3 条 TryCloudflare 隧道域名 URL，与标题所称「双源冗余容灾」自相矛盾。
- MD 断言 adobe_licensing_wf.exe 为「微软/Adobe 合法签名白文件」、家族为 AzaleaRAT，但 ground_truth 仅有下载文件名与 URL 字符串，无 PE 头、签名或 AV 标签，均不可证实。
- archive_sha256（62c1bf95…2234）在 ground_truth 中无对应字段，无法核验。
- 样本归入[高危权限诱导]与实测字节不符：全文无 UAC 弹窗、无权限授予诱导界面，实为静默 RAT 投递加载脚本，应改判子赛道。
<!-- CLAUDE_AUDIT_END -->
