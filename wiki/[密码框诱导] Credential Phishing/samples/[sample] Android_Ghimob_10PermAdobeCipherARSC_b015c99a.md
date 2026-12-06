---
title: "[sample] Android_Ghimob_10PermAdobeCipherARSC_b015c99a（巴西银行木马Ghimob 10权限假Adobe reader：resources.arsc全串自定义编码+onActivityResult 333→20死循环）"
category: 密码框诱导
platform: Android
family: Ghimob
sha256: b015c99ad510c766d7fed64aa18f1ff9a7321f062e9c6d2912144168897d166b
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Ghimob__b015c99ad5.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Ghimob__b015c99ad5"
source_pool: Pool03_StaticOnly
package_name: "com.sysdroidxx.addons"
year: 2020
target_sdk: 27
permission_count: 10
attack_surface:
  - android_l0_bare_accessibility_loop
  - android_banking_overlay_keylogger
coercion_mechanisms:
  - zero_rationale_onactivityresult_333_to_20_loop
  - persistent_notif_and_30min_alarm_coercion
evasion_techniques:
  - only_10_manifest_permissions
  - custom_base64_two_letter_arsc_string_encryption
  - blank_a11y_description_fake_adobe_reader
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-25
---

# [sample] Android_Ghimob_10PermAdobeCipherARSC_b015c99a（巴西银行木马Ghimob 10权限假Adobe reader：resources.arsc全串自定义编码+onActivityResult 333→20死循环）

> **一句话画像**：仅 **10 项权限**的巴西银行木马 `Ghimob` 实样（`com.sysdroidxx.addons` / `Instale - Adobe reader`，`Android Debug` 签名）：将全部 `resources.arsc` 字符串以自定义 Base64+双字母编码隐藏并在运行期按索引 `x.b.D(ctx, idx)` 逐条解密，冷启动零引导直跳设置页并借 `onActivityResult(333→20)` + 30 分钟定时器无限逼权。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `b015c99ad510c766d7fed64aa18f1ff9a7321f062e9c6d2912144168897d166b` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Ghimob` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.sysdroidxx.addons` / `2020` / `SDK 27` / `10 项` |
| 桌面显示名 / 无障碍列表服务名 | `Instale - Adobe reader` / `系统无障碍列表中以应用标签 'Instale - Adobe reader' 呈现（服务无独立 android:label，res/xml/serg.xml 的 descripti` |
| 签名证书主题（APK 深度解析） | `Common Name: Android Debug, Organizational Unit: Android, Organization: Unknown, Locality: Unknown, State/Province: Unknown, Country: US` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `clear` |
| 体积 | `1,026,355` 字节 |
| 本地 APK 实体路径 | [Ghimob__b015c99ad5.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Ghimob__b015c99ad5.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Ghimob__b015c99ad5.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Ghimob__b015c99ad5/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Ghimob__b015c99ad5`) |
| 挂载主事件档案 | [[[事件] BanBra巴西银行木马伪装Defensor Digital数字防护借Firebase实时操控无障碍覆盖窃密案]] |

## 2. 实际攻击手法与静态逆向实证

- **ARSC 资源池逐条索引加密 + 10 权限极简轮廓**：与 Wave 22 `80c29c90`（7 权限）印证 Ghimob 家族全线以 7–10 权限 + 密文资源表对抗静态检测。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍配置 description 留空以在系统列表中抹去用途说明；android:label 指向 @7F0B0098 伪装成 Adobe reader；所有字符串资源以自定义 Base64+双字母编码加密，运行时按 x.b.D(context, index) 逐条解密，静态直接读 arsc 只能看到密文；类名与包名强混淆（mok / a3k / x.b / yff / 
- **核心申请链摘要**：应用伪装成 'Instale - Adobe reader'，冷启动即在 onResume 中检测无障碍未开启并无任何说明页地直接 startActivityForResult 跳转系统无障碍设置，用户返回未授权就由 onActivityResult(333→20) 重跳，并辅以常驻通知与 30 分钟定时器形成无取消路径的强制授权循环。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, TRIG_BACKGROUND_OR_NOTIF_RELAUNCH, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_SYSTEM_A11Y_DESCRIPTION, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_l0_bare_accessibility_loop, android_banking_overlay_keylogger`
  - 诱导/胁迫机制：`zero_rationale_onactivityresult_333_to_20_loop, persistent_notif_and_30min_alarm_coercion`
  - 规避与对抗特征：`only_10_manifest_permissions, custom_base64_two_letter_arsc_string_encryption, blank_a11y_description_fake_adobe_reader`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验品牌-包名-官方签名强绑定、泄露 AOSP/Debug/全空字段/团伙模板证书（`CR1/CR2`、`CN=Th`、NP 南京）、伪造 `isAccessibilityTool=true`、Manifest 属性名污染、伪字体/伪 JSON 加密载荷、QS Tile 非标准入口及多系统图标别名异常。
  - **HSDR（高敏行为识别）**：拦截 700ms–15s 高频拒权循环跳转、越锁屏透明 Activity、运行期 `DexClassLoader`/`Application.attach` 反射解密、`EXTRA_COMPONENT_NAME` 直达无障碍开关及 Xposed 系统设置篡改。
  - **page-tagger / 3B-Agent（语义研判）**：识别动态换标 HTML、按语种变脸伪装、俄语故意错拼避检、“绕过受限设置”显式教唆按钮及“一词替换型”假系统保护名称，严守良性软件误报率 `< 1%`。
