---
title: "[sample] macOS_SMSSend_ZipHelp_ArchiveBillingTrojan_0e8269e4（OSX.SMSSend假压缩包解压向导实样：13.2MB双架构ObjC伪装加密归档诱骗输入手机号验证码实施高额扣费）"
category: 密码框诱导
platform: macOS/Mach-O
family: OSX.SMSSend
sha256: 0e8269e425123e3b9a8c7adc94fa5ba5e60f934db3eb61f43eeebeb40ad21654
archive_sha256: 10f66ea5cd8f963b55a3168d03b22c406ae11eb6d8a3784f5f3db2024a99c063
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\0e8269e425123e3b\SMSSend"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\SMSSend.zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_fake_archive_extractor_ui
  - sms_otp_billing_fraud_form
coercion_mechanisms:
  - fake_password_protected_archive_sms_unlock_lure
evasion_techniques:
  - 13_2mb_universal_fat_objc_self_extractor
  - hardcoded_zip_help_com_billing_backend
solvable_layers:
  - SG
  - page-tagger
  - 3B-Agent
parent_event: "[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
---

# [sample] macOS_SMSSend_ZipHelp_ArchiveBillingTrojan_0e8269e4（OSX.SMSSend假压缩包解压向导实样：13.2MB双架构ObjC伪装加密归档诱骗输入手机号验证码实施高额扣费）

> **一句话画像**：macOS 跨代社会工程诈骗实样 **`OSX.SMSSend`**（13.2 MB Universal Fat ObjC）：伪装成“需验证解锁的加密压缩包自解压程序”，在伪造安装/解压界面中诱导用户输入手机号与短信验证码以“获取解压密码”，静态直接提取其俄语区计费后端接口 **`hxxp://zip-help[.]com/?archive=`** 与 `google[.]ru` 连通性探测，实为套取高额增值短信订阅与验证码的界面诱骗木马。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `0e8269e425123e3b9a8c7adc94fa5ba5e60f934db3eb61f43eeebeb40ad21654` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/Mach-O` / `OSX.SMSSend` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `SMSSend/SMSSend` / `Universal Fat` / `13,208,680` 字节 |
| 代码签名链 / CodeSign ID | `无代码签名` / `N/A` |
| 编译器与运行时 / 静态行为命中 | `objc` / `packed_or_container_payload` |
| 本地解包实体路径 | [SMSSend](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0e8269e425123e3b/SMSSend) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\0e8269e425123e3b\SMSSend`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [SMSSend.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/SMSSend.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\SMSSend.zip`) |
| 挂载主事件档案 | [[[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram]] |

## 2. 实际攻击手法与静态逆向实证

- **从历史假解压输验证码到当代假密码框的UI心理延续**：无需任何系统漏洞，仅靠高仿解压向导表单迫使用户交出手机号与短信验证码，印证“桌面原生界面表单欺诈”跨越十余年持续有效。
- **硬编码计费后端铁证**：二进制明文保留 `hxxp://zip-help[.]com/?archive=` 交互接口与 `zLibDll` 解压伪装模块。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_archive_extractor_ui, sms_otp_billing_fraud_form`
  - 诱导/胁迫机制：`fake_password_protected_archive_sms_unlock_lure`
  - 规避与对抗特征：`13_2mb_universal_fat_objc_self_extractor, hardcoded_zip_help_com_billing_backend`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接命中无签名伪解压向导内嵌 `zip-help[.]com` 等已知扣费钓鱼域与非标准网络表单提交流程。
  - **page-tagger / 3B-Agent**：精准识别“本地压缩包解压要求填写手机号与短信验证码”这一明显违背常识的高危欺诈表单。
