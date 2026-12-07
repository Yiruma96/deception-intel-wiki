---
sha256: 6d55d90d021b0980528f56d040e78fa7b85a96f5c244e23f330f24c8e80c1cb2
family: "Crocodilus"
package: "nuttiness.pamperer.cosmetics"
app_name: "IKO"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2025-05-29 15:24:40"
analyzed_at: 2026-12-03
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\6d55d90d021b0980\\\\6d55d90d021b0980528f56d040e78fa7b85a96f5c244e23f330f24c8e80c1cb2.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\6d55d90d021b0980528f56d040e78fa7b85a96f5c244e23f330f24c8e80c1cb2.zip"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\03_未跑通_仅静态审计\\Crocodilus__6d55d90d02"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] 本地实采样本按类统计与比例基线索引.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] 本地实采样本按类统计与比例基线索引.md"
deception_subtype: android_accessibility_abuse
analysis_depth: static_metadata_plus_beh_boundary
attack_surface: ["android_accessibility", "sms_interception"]
coercion_mechanisms: ["banking_brand_lure"]
evasion_techniques: ["encrypted_stage2_dex_in_assets", "disguised_so_payload"]
solvable_layers: ["HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [样本剖析] Crocodilus / nuttiness.pamperer.cosmetics（`6d55d90d021b`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[6d55d90d021b0980528f56d040e78fa7b85a96f5c244e23f330f24c8e80c1cb2.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/6d55d90d021b0980/6d55d90d021b0980528f56d040e78fa7b85a96f5c244e23f330f24c8e80c1cb2.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6d55d90d021b0980\6d55d90d021b0980528f56d040e78fa7b85a96f5c244e23f330f24c8e80c1cb2.apk`)
> - 加密归档包：[6d55d90d021b0980528f56d040e78fa7b85a96f5c244e23f330f24c8e80c1cb2.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/6d55d90d021b0980528f56d040e78fa7b85a96f5c244e23f330f24c8e80c1cb2.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6d55d90d021b0980528f56d040e78fa7b85a96f5c244e23f330f24c8e80c1cb2.zip`，密码 `infected`)
> - 真机 UTG 与静态审计目录：[Crocodilus__6d55d90d02](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/03_%E6%9C%AA%E8%B7%91%E9%80%9A_%E4%BB%85%E9%9D%99%E6%80%81%E5%AE%A1%E8%AE%A1/Crocodilus__6d55d90d02) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Crocodilus__6d55d90d02`)

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/6d55d90d021b0980528f56d040e78fa7b85a96f5c244e23f330f24c8e80c1cb2/](https://bazaar.abuse.ch/sample/6d55d90d021b0980528f56d040e78fa7b85a96f5c244e23f330f24c8e80c1cb2/)
- **基础元数据**：文件名 `IKO.apk` | 体积 `1,961,072` B | 标签 `apk, Crocodilus` | 首次捕获 `2025-05-29 15:24:40`
- **包结构与壳层特征**：应用名 `IKO` | `minSdk=26` / `targetSdk=35` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 26 项权限）
- `android.permission.CALL_PHONE`
- `android.permission.CAMERA`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_CONTACTS`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.SEND_SMS`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.unknowing.thermosActivity`
- `nuttiness.pamperer.cosmetics.uFAWABASFEFwvh`
- `nuttiness.pamperer.cosmetics.TJydMkiWRbuz.MRlmQjhjzwF`
- `nuttiness.pamperer.cosmetics.NJWLtIfaF.qZNjmvvzOlM`
- `nuttiness.pamperer.cosmetics.TJydMkiWRbuz.rdmKJuIymoGRaV`
- `nuttiness.pamperer.cosmetics.TJydMkiWRbuz.VjdYBSczMgQj`
- `nuttiness.pamperer.cosmetics.TJydMkiWRbuz.LySOcIBihIQ`
- `nuttiness.pamperer.cosmetics.NAoCWwqxpyor`
- `nuttiness.pamperer.cosmetics.TJydMkiWRbuz.FuZhBIEyzw`
- `com.apple.treeActivity`
- `nuttiness.pamperer.cosmetics.TJydMkiWRbuz.qcdtubatsJj`
- `nuttiness.pamperer.cosmetics.TJydMkiWRbuz.oNVySSUEROdsit`

### Services（前 10 个）
- `nuttiness.pamperer.cosmetics.qrNsfPHktbXX.ARpBKilrFVPX`
- `nuttiness.pamperer.cosmetics.iRhkqgbpsuK.kiTSsznoH`
- `nuttiness.pamperer.cosmetics.iRhkqgbpsuK.AkMYyDUgEerrDn`
- `com.scariness.wrongedService`
- `com.humorist.safenessService`
- `com.flap.decayService`
- `nuttiness.pamperer.cosmetics.iRhkqgbpsuK.rtdzNIjokJIwY`
- `nuttiness.pamperer.cosmetics.dXvjqtFLitYbw`
- `nuttiness.pamperer.cosmetics.iRhkqgbpsuK.dNCGxurzQUjoF`
- `nuttiness.pamperer.cosmetics.iRhkqgbpsuK.XsjZacRzUT`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`update, pin, otp, install, overlay, chrome, security, verify, bank`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `6d55d90d021b0980528f56d040e78fa7b85a96f5c244e23f330f24c8e80c1cb2.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含 SG：实测 html_assets 为空，二阶段 UI 位于加密 assets dex 内，页面文本不可静态解出。
- **落盘二进制精确校验**：`SHA-256 = 6d55d90d021b0980528f56d040e78fa7b85a96f5c244e23f330f24c8e80c1cb2` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//6d55d90d021b0980//6d55d90d021b0980528f56d040e78fa7b85a96f5c244e23f330f24c8e80c1cb2.apk)

**实证复核摘要**：该样本静态可见为无障碍+设备管理员高权木马外壳，真实钓鱼逻辑藏于加密 dex/assets，Bot 可确认滥用面与载荷隐藏结构，但无法静态确认密码框或银行覆盖层；静态分析止于加密载荷边界。

**本地磁盘实测证据锚点**：
- 清单声明 BIND_ACCESSIBILITY_SERVICE、BIND_DEVICE_ADMIN 以及短信读写收发、联系人读取权限，并含 MEDIA_PROJECTION 前台服务能力
- assets 下并存 encroc1.dex/encroc2.dex 加密 dex 与 lib1–lib7.so 伪库，ui_pwd_hits 仅命中 password/bank 两串

**自查纠偏记录（较旧版报告修正项）**：
- 外部标记 CRED_NO_OVERLAY：分类为密码框诱导，但包内无 HTML 覆盖层资产，覆盖层/登录框需二阶段解密或远程下发才能验证
- assets/encroc1.dex 与 encroc2.dex 为加密载荷，静态无法确认其中的钓鱼 UI 实现
<!-- CLAUDE_AUDIT_END -->
