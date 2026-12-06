---
title: "[sample] WinBAT_AzaleaRAT_2026Dec_TryCloudflareAdobeCredUISideload_1a87bd59（2026-12-03 AzaleaRAT双源落盘脚本t.bat：TryCloudflare与裸IP双兜底下载Adobe白文件adobe_licensing_wf.exe侧加载credui.dll）"
category: 高危权限诱导
platform: Windows/BAT
family: AzaleaRAT
sha256: 1a87bd5904bf9321c7a8ebe076bf6894decf554c9f31dc83662e49572e9bb6da
archive_sha256: 62c1bf959bffad02d0fd96337f7c2d10f836d440eba85057182553ff970a2234
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1a87bd5904bf9321\1a87bd5904bf9321c7a8ebe076bf6894decf554c9f31dc83662e49572e9bb6da.bat"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\1a87bd5904bf9321c7a8ebe076bf6894decf554c9f31dc83662e49572e9bb6da.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - windows_dll_sideloading_adobe_credui
  - trycloudflare_quick_tunnel_abuse
coercion_mechanisms:
  - temp_folder_signed_adobe_binary_execution_camouflage
evasion_techniques:
  - trycloudflare_plus_raw_ip_dual_fallback_c2
  - legitimate_adobe_licensing_wf_exe_credui_dll_sideload
  - randomized_localappdata_temp_staging
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] 滥用TryCloudflare云隧道与WebDAV挂载酷似本地下载目录的假PDF快捷方式投递远控.md"
analyzed_at: 2026-12-07
wave: overnight-wave-33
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
