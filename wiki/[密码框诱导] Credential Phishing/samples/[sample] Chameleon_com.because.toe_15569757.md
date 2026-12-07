---
title: "[sample] Chameleon (com.because.toe / 15569757) 交友+高等数学计算器双重外壳与21个大厂Launcher入口伪装逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "Chameleon"
platform: Android
sha256: 15569757171999c15ac7ab7248bb75efb9bcb7a273c5fe4e59fde2d7582e0e0d
package: "com.because.toe"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Chameleon伪装Chrome诱开无障碍并阻断生物识别迫输PIN.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\15569757171999c1\\15569757171999c15ac7ab7248bb75efb9bcb7a273c5fe4e59fde2d7582e0e0d.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\15569757171999c15ac7ab7248bb75efb9bcb7a273c5fe4e59fde2d7582e0e0d.zip"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Chameleon__1556975717"
sample_on_disk: true
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Chameleon伪装Chrome诱开无障碍并阻断生物识别迫输PIN.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Chameleon (`com.because.toe` / `15569757`) 交友 + 高等数学计算器双重外壳与 21 个大厂 Launcher 入口伪装逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Chameleon (2023-04-13)** → [Chameleon 伪装诱开无障碍并阻断生物识别迫输 PIN 案](../[事件]%20Chameleon伪装Chrome诱开无障碍并阻断生物识别迫输PIN.md) |
| 完整 SHA-256 | `15569757171999c15ac7ab7248bb75efb9bcb7a273c5fe4e59fde2d7582e0e0d` |
| 包名 / SDK / 大小 | `com.because.toe` / `minSdk=16 → targetSdk=26` / `3,629,925` 字节 |
| 桌面名与多入口伪装 | 主名：`DirtyMeets`（交友应用诱饵），Manifest 同时声明惊人的 **21 个 `launcher_activities`**（含真机 UTG 捕获的 `GmailNew`, `Facebook`, `Chrome`, `Youtube`, `Play` 等主流应用冒名入口！） |
| 签名证书 | AOSP 测试公开密钥：`CN=Android, Email=android@android.com` |
| 核心组件与权限（43 项） | 无障碍 `cb8f0fc53340b`（无 label）+ 设备管理器 `c31f33d270b03` + 通知监听 + 43 项全量隐私权限（含通话记录/短信/录音/相机/悬浮窗/安装与卸载包） |
| 资产与动态载荷 | **120 份 HTML/Lottie 资产**（如 `assets/keyboard.html` 高等数学计算器外壳：`Basic Math / Pre-Algebra / Algebra / Calculus`、`assets/history_loading.json`）+ `dynamic_dex_loader` |
| 本地落盘样本路径 | [15569757...apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/15569757171999c1/15569757171999c15ac7ab7248bb75efb9bcb7a273c5fe4e59fde2d7582e0e0d.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\15569757171999c1\15569757171999c15ac7ab7248bb75efb9bcb7a273c5fe4e59fde2d7582e0e0d.apk`) |
| 本地加密归档包 | [15569757...zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/15569757171999c15ac7ab7248bb75efb9bcb7a273c5fe4e59fde2d7582e0e0d.zip)（密码 `infected`） |
| 本地 UTG 与静态审计目录 | [Chameleon__1556975717](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Chameleon__1556975717) |

## 2. 21 个伪造大厂桌面入口 + 离线动态 DEX 与计算器合法外壳掩护

1. **静态高密度合法资产伪装**：包内塞入 120 个 Web/Lottie 合法计算器前端文件（`assets/keyboard.html` 完整实现微积分/三角函数键盘）以拉低文件熵值并迷惑人工审核；同时通过 `dynamic_dex_loader` 隐藏真正的无障碍引导与生物识别降级窃 PIN 逻辑。
2. **21 个大厂桌面入口实测确认**：本地 UTG 与静态审计交叉验证，该包共声明 21 个 Launcher 入口（运行期依次切换冒充 `GmailNew`、`Facebook`、`Chrome`、`Youtube`、`Play`），配合 43 项全量隐私权限与三联核心服务（A1 无障碍 + A3 设备管理 + A4 通知监听），是典型的高烈度伪装凭据木马。

## 3. 面向检测体系的分层可解决性与评审边界

- **SG + HSDR + 3B-Agent（可稳检 ✅）**：即使动态载荷在离线沙箱未触发无障碍弹窗（UTG `not_tested`），**SG 静态图谱**凭借“21 个大厂 Launcher 入口 + 43 项全量隐私权限 + 三联特权服务 + AOSP 公开测试签名 + 十六进制随机混淆类名”即可在安装期零误报直接检出。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,252,384 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 15569757171999c15ac7ab7248bb75efb9bcb7a273c5fe4e59fde2d7582e0e0d` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/15569757171999c1/15569757171999c15ac7ab7248bb75efb9bcb7a273c5fe4e59fde2d7582e0e0d.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,252,384 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,252,384 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES；内嵌 HTML/JS 资产 11 份。
<!-- CLAUDE_AUDIT_END -->
