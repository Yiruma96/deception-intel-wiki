---
title: "[sample] Android_PUXIS_TrojanSignalRaiffeisen_97f855ed（PUXIS木马化Signal开源包伪装奥地利Raiffeisen银行SmsSecurity：空壳无障碍劫持USSD与伪System弹窗）"
category: 密码框诱导
platform: Android
family: PUXIS
sha256: 97f855edffd0394f772fe2558eed4e28b757760d16ac125a352d5459497249ac
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\PUXIS__97f855edff.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\PUXIS__97f855edff"
source_pool: Pool02_UTG_NoA11y
package_name: "org.thoughtcrime.securesms"
year: 2016
target_sdk: 19
permission_count: 22
attack_surface: ["android_trojanized_signal", "ussd_interception"]
coercion_mechanisms: ["fake_bank_security_component", "noncancelable_system_dialog"]
evasion_techniques: ["hijacked_popular_package_name", "blank_a11y_description"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-22
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Android_PUXIS_TrojanSignalRaiffeisen_97f855ed（PUXIS木马化Signal开源包伪装奥地利Raiffeisen银行SmsSecurity：空壳无障碍劫持USSD与伪System弹窗）

> **一句话画像**：直接盗用 Signal 开源包名 `org.thoughtcrime.securesms` 却伪装成奥地利 **Raiffeisen 银行** `Raiffeisen SmsSecurity` 的实样（22 权限）：注册无 label、无 description 的静默无障碍服务专盯 `com.android.phone` 的 USSD/AlertDialog 弹窗，并以 `NoAnimation.Theme.BlackScreen` 路由配合不可取消的伪 `System` 错误框窃取银行交易凭据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `97f855edffd0394f772fe2558eed4e28b757760d16ac125a352d5459497249ac` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `PUXIS` |
| 包名 / 年份 / `targetSdk` / 权限数 | `org.thoughtcrime.securesms` / `2016` / `SDK 19` / `22 项` |
| 桌面显示名 / 无障碍列表服务名 | `Raiffeisen SmsSecurity` / `服务未声明 android:label 与 android:description，系统无障碍列表仅回落到应用名 Raiffeisen SmsSecurity，无任何功能说明文字` |
| 签名证书主题（APK 深度解析） | `Common Name: DljvAnVTbehXAaBdhftv, Organization: gDpnLsyhyTXTtOV, Locality: vnRneAsMinVuSDD, State/Province: cjueuOuASci, Country: CD` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `clear` |
| 体积 | `1,840,678` 字节 |
| 本地 APK 实体路径 | [PUXIS__97f855edff.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/PUXIS__97f855edff.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\PUXIS__97f855edff.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/PUXIS__97f855edff/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\PUXIS__97f855edff`) |
| 挂载主事件档案 | [[[事件] Exobot仿冒奥地利BAWAG银行安全组件加密二阶段覆盖窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **开源加密通讯包名套壳银行安全组件**：签名证书为随机字符串（`CN=DljvAnVT...`），与官方 Signal 证书完全不符；`SG` 通过“知名包名-官方签名指纹绑定表”可零误报秒杀。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务刻意留空 label 与 description 以避免暴露用途；弹窗以硬编码 "System" 为标题冒充系统；主入口使用 NoAnimation.Theme.BlackScreen 黑屏主题实现无痕路由；额外声明 xpack.ActUpdate / xpack.ActDefault / FirstActivity 三个自有 action 的隐藏入口 Activ
- **核心申请链摘要**：该样本完全不向用户做任何无障碍开启引导，而是以无 label/无 description 的空壳无障碍服务静默预置、专监听 com.android.phone 的 AlertDialog/USSD 弹窗，配合伪造的不可取消系统级"System/Error"弹窗完成话术欺骗。
- **命中的原子行为模式标签**：`CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_OVERLAY_MASK_OR_GUIDE, COERCE_NO_SKIP_NON_CANCELABLE, ID_SYSTEM_OR_BRAND_IMPERSONATION, LURE_SYSTEM_ERROR_OR_OPTIMIZE`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_trojanized_signal_package, android_ussd_dialog_interception`
  - 诱导/胁迫机制：`fake_austrian_raiffeisen_bank_sms_security, non_cancelable_fake_system_error_dialog`
  - 规避与对抗特征：`hijacked_org_thoughtcrime_securesms_pkg, blank_a11y_label_and_description, blackscreen_noanimation_routing`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验包名-品牌-签名证书三方一致性（识别伪 `Google Inc.` / 泄露 AOSP 测试密钥 / 白牌 ODM 证书 / 随机自签证书）、Unicode 同形字与空行/换行异常、`sharedUserId` / 多别名伪装与最小权限无障碍壳特征。
  - **HSDR（高敏行为识别）**：捕获冷启动秒禁桌面图标、短周期循环跳转 `ACCESSIBILITY_SETTINGS`、毫秒级延迟在设置页叠加透明引导窗、运行期 `BaseDexClassLoader` 动态解密 DEX 与获权后 `GLOBAL_ACTION_BACK/HOME` 反卸载拦截。
  - **page-tagger / 3B-Agent（语义研判）**：识别高仿系统无障碍列表 HTML、手势动画遮罩、“忽略系统隐私警告”/“Google 侵犯隐私”反安全教唆及“工具/疫情外壳 vs 银行/GPay 表单”语义背离，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — SG 可覆盖银行安全组件提示与无障碍描述等文本，但 ground_truth 仅实测到 password/login/bank 字符串与伪系统弹窗线索。
- **落盘二进制精确校验**：`SHA-256 = 97f855edffd0394f772fe2558eed4e28b757760d16ac125a352d5459497249ac` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/PUXIS__97f855edff.apk)

**实证复核摘要**：木马化 Signal 包伪装奥地利 Raiffeisen SmsSecurity，无障碍服务、短信/联系人权限与私网 C2 均获字节级确认；其欺骗载体是伪系统弹窗与 USSD 劫持而非密码框，应改归后台窃密子轨。静态边界：单 DEX 未加壳可解析，但弹窗与 USSD 交互细节来自 MD 而非 ground_truth。

**本地磁盘实测证据锚点**：
- 清单含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、READ/RECEIVE/SEND_SMS、READ_CONTACTS、READ_CALL_LOG、BROADCAST_SMS、WRITE_SMS 等权限，ui_pwd_hits 为 password/login/bank。
- 硬编码私网 C2：hxxp://10[.]0[.]3[.]50、hxxp://10[.]10[.]28[.]164/mms/wapenc、hxxp://10[.]102[.]61[.]238:8002；包名为 org.thoughtcrime.securesms。

**自查纠偏记录（较旧版报告修正项）**：
- 【密码框诱导】与实测不符：伪 System 弹窗与 USSD 劫持均非密码框/网页登录框，属后台窃密与权限滥用。
- 包名 org.thoughtcrime.securesms 与 Signal 官方包冲突（DUP_PKG_CLUSTER），入库需去重/合并簇。
- 缺 taxonomy/parent 字段（E8-MISSING-*）。
<!-- CLAUDE_AUDIT_END -->
