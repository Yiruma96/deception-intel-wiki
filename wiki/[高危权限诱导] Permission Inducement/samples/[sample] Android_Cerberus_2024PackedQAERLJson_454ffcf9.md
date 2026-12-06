---
title: "[sample] Android_Cerberus_2024PackedQAERLJson_454ffcf9（2024 Cerberus假Chrome加壳样本：加密资产qAERL.json反射装载+零描述隐形无障碍+AOSP密钥）"
category: 高危权限诱导
platform: Android
family: Cerberus
sha256: 454ffcf9ef438d5d3eee894d0b2f21326935857da76d5720a8dc0eeda8280f59
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Cerberus__454ffcf9ef.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Cerberus__454ffcf9ef"
source_pool: Pool03_StaticOnly
package_name: "crack.base.hawk"
year: 2024
target_sdk: 29
permission_count: 20
attack_surface:
  - android_packed_json_asset_a11y_trojan
coercion_mechanisms:
  - fake_chrome_browser_a11y_impersonation
evasion_techniques:
  - encrypted_asset_qaerl_json_reflection_loader
  - zero_description_chrome_a11y_label
  - leaked_aosp_test_key_20_perms
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Cerberus安卓银行木马伪装Flash播放器隐藏图标并循环诱导开启无障碍服务与设备管理器.md"
analyzed_at: 2026-12-07
wave: overnight-wave-25
---

# [sample] Android_Cerberus_2024PackedQAERLJson_454ffcf9（2024 Cerberus假Chrome加壳样本：加密资产qAERL.json反射装载+零描述隐形无障碍+AOSP密钥）

> **一句话画像**：2024 年捕获的 `Cerberus` 20 权限加壳实样（`crack.base.hawk` / `Chrome`，泄露 AOSP 测试密钥签名）：无障碍服务名冒充 `Chrome` 且彻底省略 `android:description` 使系统授权页无用途说明，全部引导窗与银行覆盖逻辑加密藏于伪 JSON 资产 **`qAERL.json`** 中由 Application 阶段反射装载。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `454ffcf9ef438d5d3eee894d0b2f21326935857da76d5720a8dc0eeda8280f59` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Cerberus` |
| 包名 / 年份 / `targetSdk` / 权限数 | `crack.base.hawk` / `2024` / `SDK 29` / `20 项` |
| 桌面显示名 / 无障碍列表服务名 | `Chrome` / `Chrome` |
| 签名证书主题（APK 深度解析） | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: Californ` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `packed_or_encrypted` |
| 体积 | `3,611,460` 字节 |
| 本地 APK 实体路径 | [Cerberus__454ffcf9ef.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Cerberus__454ffcf9ef.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Cerberus__454ffcf9ef.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Cerberus__454ffcf9ef/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Cerberus__454ffcf9ef`) |
| 挂载主事件档案 | [[[事件] Cerberus安卓银行木马伪装Flash播放器隐藏图标并循环诱导开启无障碍服务与设备管理器]] |

## 2. 实际攻击手法与静态逆向实证

- **伪 `.json` 加密资产载荷实证**：将二进制 DEX 伪装为 `.json` 配置文件绕过常规压缩包扫描，`SG` 熵值+魔数检测配合 AOSP 测试密钥即可准确告警。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务 android:label="Chrome" 且完全没有 android:description，系统无障碍列表中不显示任何用途说明，警告文案被挤出；应用 label 同为 Chrome 但包名为 crack.base.hawk；全部类名/方法名为随机字母串（如 oxehxewpkoyayan、uktwfcvalo）；多个 label="" + Theme.No
- **核心申请链摘要**：以 label=Chrome 的隐形无障碍服务（无 description）搭配加密资产 qAERL.json 在 Application 启动阶段反射装载二阶段载荷，引导弹窗与跳转无障碍设置的全部话术均在加密载荷内，静态仅能确认其伪装身份与读屏能力。
- **命中的原子行为模式标签**：`CARRIER_SYSTEM_A11Y_DESCRIPTION, ID_SYSTEM_OR_BRAND_IMPERSONATION, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD, DROPPER_STAGE1_INSTALL_OR_EMBEDDED, TRIG_COLD_START_BLOCK, ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_packed_json_asset_a11y_trojan`
  - 诱导/胁迫机制：`fake_chrome_browser_a11y_impersonation`
  - 规避与对抗特征：`encrypted_asset_qaerl_json_reflection_loader, zero_description_chrome_a11y_label, leaked_aosp_test_key_20_perms`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验品牌-包名-官方签名强绑定、泄露 AOSP/Debug/全空字段/团伙模板证书（`CR1/CR2`、`CN=Th`、NP 南京）、伪造 `isAccessibilityTool=true`、Manifest 属性名污染、伪字体/伪 JSON 加密载荷、QS Tile 非标准入口及多系统图标别名异常。
  - **HSDR（高敏行为识别）**：拦截 700ms–15s 高频拒权循环跳转、越锁屏透明 Activity、运行期 `DexClassLoader`/`Application.attach` 反射解密、`EXTRA_COMPONENT_NAME` 直达无障碍开关及 Xposed 系统设置篡改。
  - **page-tagger / 3B-Agent（语义研判）**：识别动态换标 HTML、按语种变脸伪装、俄语故意错拼避检、“绕过受限设置”显式教唆按钮及“一词替换型”假系统保护名称，严守良性软件误报率 `< 1%`。
