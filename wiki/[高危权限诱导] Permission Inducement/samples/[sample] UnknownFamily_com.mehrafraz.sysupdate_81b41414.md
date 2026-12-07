---
sha256: 81b414149ac1dc0eda2758a46d4fb8ebabc082e380a27a7dbac1339d76cd3dc4
family: "UnknownFamily"
package: "com.mehrafraz.sysupdate"
app_name: "سرویس به‌روزرسانی سیستم"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2026-12-03 00:32:04"
analyzed_at: 2026-12-03
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\81b414149ac1dc0e\\\\81b414149ac1dc0eda2758a46d4fb8ebabc082e380a27a7dbac1339d76cd3dc4.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\81b414149ac1dc0eda2758a46d4fb8ebabc082e380a27a7dbac1339d76cd3dc4.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Brokewell与Anatsa与RemControl与Hirudo假更新绕受限设置.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Brokewell与Anatsa与RemControl与Hirudo假更新绕受限设置.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: deep_byte_verified
attack_surface: ["sms_interception", "contact_harvesting"]
coercion_mechanisms: ["fake_system_update_lure"]
evasion_techniques: ["direct_ip_c2_without_dns", "tiny_payload_footprint"]
solvable_layers: ["HSDR"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [样本剖析] UnknownFamily / com.mehrafraz.sysupdate（`81b414149ac1`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[81b414149ac1dc0eda2758a46d4fb8ebabc082e380a27a7dbac1339d76cd3dc4.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/81b414149ac1dc0e/81b414149ac1dc0eda2758a46d4fb8ebabc082e380a27a7dbac1339d76cd3dc4.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\81b414149ac1dc0e\81b414149ac1dc0eda2758a46d4fb8ebabc082e380a27a7dbac1339d76cd3dc4.apk`)
> - 加密归档包：[81b414149ac1dc0eda2758a46d4fb8ebabc082e380a27a7dbac1339d76cd3dc4.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/81b414149ac1dc0eda2758a46d4fb8ebabc082e380a27a7dbac1339d76cd3dc4.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\81b414149ac1dc0eda2758a46d4fb8ebabc082e380a27a7dbac1339d76cd3dc4.zip`，密码 `infected`)

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/81b414149ac1dc0eda2758a46d4fb8ebabc082e380a27a7dbac1339d76cd3dc4/](https://bazaar.abuse.ch/sample/81b414149ac1dc0eda2758a46d4fb8ebabc082e380a27a7dbac1339d76cd3dc4/)
- **基础元数据**：文件名 `guard.apk` | 体积 `16,938` B | 标签 `apk, signed, sms-stealer` | 首次捕获 `2026-12-03 00:32:04`
- **包结构与壳层特征**：应用名 `سرویس به‌روزرسانی سیستم` | `minSdk=21` / `targetSdk=28` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 6 项权限）
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.READ_CONTACTS`
- `android.permission.READ_SMS`
- `android.permission.RECEIVE_SMS`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.mehrafraz.sysupdate.GrantActivity`

### Services（前 10 个）
- 无

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `http://138.124.102.163:2083/collect`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`update, pin, install`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `81b414149ac1dc0eda2758a46d4fb8ebabc082e380a27a7dbac1339d76cd3dc4.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — 无任何 UI 密码框或页面诱骗文案，纯后台短信/联系人窃取，SG 不适用。
- **落盘二进制精确校验**：`SHA-256 = 81b414149ac1dc0eda2758a46d4fb8ebabc082e380a27a7dbac1339d76cd3dc4` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//81b414149ac1dc0e//81b414149ac1dc0eda2758a46d4fb8ebabc082e380a27a7dbac1339d76cd3dc4.apk)

**实证复核摘要**：16.9KB 小样本静态实测为向直连 IP 回传短信与联系人的零无障碍窃取器，权限面清晰但无诱骗 UI；MD 记录的系统更新服务伪装属元数据层，运行时行为受静态边界限制。

**本地磁盘实测证据锚点**：
- 实测硬编码 C2 为 hxxp://138[.]124[.]102[.]163:2083/collect，权限组合为 READ_SMS、RECEIVE_SMS、READ_CONTACTS、QUERY_ALL_PACKAGES
- 样本仅 16,938 字节、单 dex 7,336 字节且无 packer 命中，a11y_and_perm_hits 不含 BIND_ACCESSIBILITY_SERVICE/AccessibilityService

**自查纠偏记录（较旧版报告修正项）**：
- MD 归入高危权限诱导，但实测 a11y_and_perm_hits 无任何无障碍项且无诱导 UI，仅有短信/联系人权限，应改判零 a11y 窃密子轨
<!-- CLAUDE_AUDIT_END -->
