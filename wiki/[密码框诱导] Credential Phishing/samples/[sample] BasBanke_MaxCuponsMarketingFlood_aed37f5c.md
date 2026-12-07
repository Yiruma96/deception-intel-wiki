---
title: "[sample] BasBanke_MaxCuponsMarketingFlood_aed37f5c（真机UTG：优惠券按需触发+多行返利广告淹没无障碍说明+字节数组加密文案）"
category: 密码框诱导
platform: Android
family: basbanke
sha256: aed37f5c9ac97d0ed484a2b3cd23b04c943326d2ffe6472b0e01e03bc616844a
first_seen: 2019
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] BasBanke伪装清理工具潜伏七大巴西银行覆盖界面与按需触发无障碍窃密.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\basbanke__aed37f5c9a.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\basbanke__aed37f5c9a"
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 密码框诱导, basbanke]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: local_android_pool
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] BasBanke伪装清理工具潜伏七大巴西银行覆盖界面与按需触发无障碍窃密.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] BasBanke_MaxCuponsMarketingFlood_aed37f5c（真机UTG：优惠券按需触发+多行返利广告淹没无障碍说明+字节数组加密文案）

> **一句话核心结论**：真机 UTG 实测巴西银行木马 BasBanke（`Max Cupons`），点击首屏 `Ativar Cupom!!` 才按需触发不可取消弹窗与 `onResume` 死循环重跳，并用“每周返现 20R$~190R$、官方支持”多行营销广告条目淹没系统无障碍说明，同时将引导文案全量字节数组加密。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `aed37f5c9ac97d0ed484a2b3cd23b04c943326d2ffe6472b0e01e03bc616844a` |
| 威胁家族 / 平台 / 年份 | **basbanke** / Android / `2019` |
| 包名 / 桌面显示名 | `pine.coyzinhu.infee` / `Max Cupons` |
| 宣称伪装品牌 | Max Cupons（自称"Aplicativo oficial da rede Max Cupons"的优惠券/票券返利网络） |
| 系统无障碍列表服务名 | `Max Cupons` |
| 静态可见性 / 来源池 | `partial_dynamic_or_remote` / `MalRadar_2014_2021` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] BasBanke伪装清理工具潜伏七大巴西银行覆盖界面与按需触发无障碍窃密]] |
| 本地 APK 实体路径 | [basbanke__aed37f5c9a.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/basbanke__aed37f5c9a.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\basbanke__aed37f5c9a.apk`, `1,681,843` 字节) |
| 本地真机 UTG 实测目录 | [basbanke__aed37f5c9a](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/basbanke__aed37f5c9a) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\basbanke__aed37f5c9a`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：伪装成优惠券应用 Max Cupons 的巴西银行木马，在首屏按钮"Ativar Cupom!!"点击后弹不可取消的原生 Msgbox 教用户进入"设置>无障碍"，随即跳转系统无障碍页，并在 onResume 中检测状态标记无休止重弹重跳直至授权，无障碍服务名与说明均沿用优惠券品牌话术掩盖其银行仿冒点击能力。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍配置 res/xml/teste2 仅声明 android:description，未设置 android:label，使系统无障碍列表直接显示应用名 Max Cupons；description 用多行营销条目（每周多张票券、20R$~190R$ 折扣、官方支持）淹没真正的权限诉求；所有引导文案以字节数组+BA.__b 运行期解密，静态不可读；多个 Activity 统一 androi
- **命中自动化行为模式标签**：`TRIG_FEATURE_ON_DEMAND`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_WEBVIEW_REMOTE_URL`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`LURE_PRIVACY_GUARANTEE_CLAIM`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：揭示“营销长文稀释法”对抗系统无障碍描述框，以及 `TRIG_FEATURE_ON_DEMAND`（需点业务按钮才暴露诱导）对自动化动态分析的逃逸效果。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、伪造系统名/控制符/多换行及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询强跳系统设置、设置页叠加遮罩、拒权死循环重拉及后续跨应用覆盖/反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、假更新/假安全盾牌 WebView 浮层与设置页指引遮罩 | **直接命中** |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂，阻断假更新、关盾与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_native_bank_overlay_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`feature_on_demand_activate_coupon_cta`, `non_cancelable_msgbox_onresume_loop`, `marketing_discount_bullets_drowning_a11y_desc`
- **对抗规避手法（`evasion_techniques`）**：`byte_array_encrypted_lure_strings`, `missing_a11y_label_fallback_to_brand`, `privacy_guarantee_lure`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,191,644 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = aed37f5c9ac97d0ed484a2b3cd23b04c943326d2ffe6472b0e01e03bc616844a` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/basbanke__aed37f5c9a.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,191,644 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, READ_CONTACTS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,191,644 字节），packer_hits 为空，AndroidManifest 声明 34 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS。
<!-- CLAUDE_AUDIT_END -->
