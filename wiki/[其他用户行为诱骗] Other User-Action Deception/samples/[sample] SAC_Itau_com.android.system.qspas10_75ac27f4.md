---
title: "[sample] S.A.C ITAÚ 2026 (com.android.system.qspas10 / 75ac27f4) 单权限投放器假Google Play Protect徽章串联VPN与未知来源Session安装逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "Brazil_Itau_2026"
platform: Android
sha256: 75ac27f46332584b7c8ded625e75c6a019d7d90575f622922596ec0590db92ea
package: "com.android.system.qspas10"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\Unattributed__75ac27f463.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Unattributed__75ac27f463"
sample_on_disk: true
attack_surface: ["android_package_installer", "android_vpn_service"]
coercion_mechanisms: ["fake_play_protect_badge", "vpn_then_unknown_sources_chain"]
evasion_techniques: ["single_permission_stage1_dropper", "encrypted_embedded_stage2"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
track: 其他用户行为诱骗
source_pool: local_android_pool
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] S.A.C ITAÚ 2026 (com.android.system.qspas10 / 75ac27f4) 单权限投放器假Google Play Protect徽章串联VPN与未知来源Session安装逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Brazil_Itau_2026** (2026) → [2026 巴西 Itaú 企业银行与 S.A.C 优化页诱开无障碍窃密案](../%5B%E4%BA%8B%E4%BB%B6%5D%202026%E5%B7%B4%E8%A5%BFIta%C3%BA%E4%BC%81%E4%B8%9A%E9%93%B6%E8%A1%8C%E4%B8%8ES.A.C%E4%BC%98%E5%8C%96%E9%A1%B5%E5%80%9F%E6%9C%AA%E7%9F%A5%E6%9D%A5%E6%BA%90Session%E4%B8%8E%E5%8D%95%E6%8C%89%E9%92%AE%E5%90%91%E5%AF%BC%E8%AF%B1%E5%BC%80%E6%97%A0%E9%9A%9C%E7%A2%8D%E7%AA%83%E5%AF%86%E6%A1%88.md) |
| 完整 SHA-256 | `75ac27f46332584b7c8ded625e75c6a019d7d90575f622922596ec0590db92ea` |
| 包名 / 年份 / 大小 | `com.android.system.qspas10` / 2026 / `6,328,682` 字节 |
| 桌面名 / 无障碍服务 | 桌面：S.A.C ITAÚ ｜ 无障碍：`二阶段/嵌包或无直接声明` |
| 静态能力位 | `canRetrieveWindowContent=False` · `canPerformGestures=False` · `isAccessibilityTool=False` · 监听范围：全局通配（未限定 packageNames） |
| 共现高危权限 | `REQUEST_INSTALL_PACKAGES` |
| 静态可见性 / 真机复现 | `partial_dynamic_or_remote` ｜ 真机 UTG 已复现（`8` 节点 / `12` 边，拒权结果：`RELAUNCHED_LURE_DIALOG`） |
| 本地落盘样本路径 | [Unattributed__75ac27f463.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Unattributed__75ac27f463.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Unattributed__75ac27f463.apk`) |
| 真机 UTG 与静态审计目录 | [Unattributed__75ac27f463](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Unattributed__75ac27f463) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Unattributed__75ac27f463`) |

## 2. 完整 UI 诱导链与真机 UTG 实测剖析
1. **单权限极简外衣（仅 `REQUEST_INSTALL_PACKAGES`）**：样本包名冒充系统命名空间 `com.android.system.qspas10`，静态仅声明 1 项敏感权限且无任何无障碍服务声明，专为绕过静态多权限风控与 Android 13–15 侧载受限拦截而设计。
2. **真机 UTG 实测四段式接管链（8 节点 / 12 边）**：
   - Step 1：先弹系统 VPN 连接授权框建立流量代理；
   - Step 2–3：强跳“允许来自此来源”设置页逼迫放行未知来源安装；
   - Step 4–5：全屏锁死界面展示伪造的 **`Otimizando sistema`（正在优化系统）+ `✓ Google Play Protect 已验证`** 假进度条，后台静默通过 `PackageInstaller.Session` 安装加密内嵌二阶段恶意包并由 `RcvJbrzn.d` 广播拉起直跳无障碍设置，同时自禁用一阶段投放器抹痕；
   - 拒权循环：真机拒绝无障碍授权后持续重弹“此应用需要访问权限才能运行”诱导框（`RELAUNCHED_LURE_DIALOG`）。

## 3. 代码锚点与逐字话术证据
- **代码锚点**：`com.android.system.qspas10.MainActivity.J / k / l / L`；广播接收器 `com.android.system.qspas10.RcvJbrzn.d`。
- **逐字原文**：`"S.A.C ITAÚ"` ｜ `"Aguarde o procedimento... / Otimizando sistema"` ｜ `"✓ Google Play Protect 已验证"` ｜ `"Para continuar, ative a permissão de instalação de fontes desconhecidas nas configurações."`。

## 4. 面向检测体系的分层可解决性与评审边界
- **HSDR + page-tagger + 3B-Agent 完整穿透一阶段单权限投放器（✅）**：外层仅 1 项权限使静态权限阈值规则失效，但 **SG** 检出非系统签名冒用 `com.android.system.*` 与内嵌加密 APK；**HSDR + page-tagger** 在 VPN→未知来源→假 Google Play Protect 认证页→Session 安装链中段即可阻断，阻止二阶段无障碍载荷落地。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 未加固单 dex，假 Play Protect 徽章与安装向导页为应用内原生界面，SG 可介入其文本层；但 stage1 无任何密码输入框，密码框子轨不成立。
- **落盘二进制精确校验**：`SHA-256 = 75ac27f46332584b7c8ded625e75c6a019d7d90575f622922596ec0590db92ea` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//Unattributed__75ac27f463.apk)

**实证复核摘要**：约 6.3MB 未加固单 dex 应用，以单一安装包权限配合 VPN 服务权限构成安装会话投放器，未见任何凭据输入界面。stage2 载入后的银行覆盖层行为超出本次静态边界，应改判为静默投递器子轨而非密码框诱导。

**本地磁盘实测证据锚点**：
- manifest 共 8 项权限，a11y_and_perm_hits 仅 REQUEST_INSTALL_PACKAGES，另含 BIND_VPN_SERVICE；dex_count=1、total_dex_bytes=450696、packer_hits 为空。
- APK 共 99 个条目、ui_pwd_hits 仅 ['login']，无 urls、无 html_assets，符合以 Session 安装包投递 stage2 的静默投放器特征。

**自查纠偏记录（较旧版报告修正项）**：
- 分类为[密码框诱导]但 stage1 无覆盖层、无 a11y 组件，ui_pwd_hits 仅命中字符串 'login'，html_assets 与 urls 均为空
- MD 攻击面声称 android_accessibility，但 ground_truth 权限中不含任何无障碍组件（该能力应位于加密 stage2，超出本地静态边界）
<!-- CLAUDE_AUDIT_END -->
