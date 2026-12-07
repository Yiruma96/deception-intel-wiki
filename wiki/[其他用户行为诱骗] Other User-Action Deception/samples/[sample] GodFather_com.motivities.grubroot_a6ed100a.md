---
sha256: a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782
family: "GodFather"
package: "com.motivities.grubroot"
app_name: ""
track: 其他用户行为诱骗
source: MalwareBazaar
first_seen: "2026-04-06 06:08:18"
analyzed_at: 2026-12-03
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\a6ed100ae42e4fda\\\\a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.zip"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\GodFather__a6ed100ae4"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
attack_surface: ["android_accessibility", "media_projection"]
coercion_mechanisms: ["accessibility_bait", "screen_capture_bait"]
evasion_techniques: ["installed_app_recon", "foreground_service_persistence"]
solvable_layers: ["HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [样本剖析] GodFather / com.motivities.grubroot（`a6ed100ae42e`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a6ed100ae42e4fda/a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a6ed100ae42e4fda\a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.apk`)
> - 加密归档包：[a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.zip`，密码 `infected`)
> - 真机 UTG 与静态审计目录：[GodFather__a6ed100ae4](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/GodFather__a6ed100ae4) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\GodFather__a6ed100ae4`)

- **主归属赛道**：密码框诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782/](https://bazaar.abuse.ch/sample/a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782/)
- **基础元数据**：文件名 `a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.apk` | 体积 `4,134,252` B | 标签 `apk, GodFather, signed` | 首次捕获 `2026-04-06 06:08:18`
- **包结构与壳层特征**：应用名 `` | `minSdk=26` / `targetSdk=33` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 7 项权限）
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.motivities.grubroot.selffertility`
- `com.google.android.gms.common.api.GoogleApiActivity`
- `com.motivities.grubroot.smitten`
- `com.motivities.grubroot.illuviums`
- `com.motivities.grubroot.truthfully`

### Services（前 10 个）
- `com.motivities.grubroot.tatouays`
- `com.motivities.grubroot.Collier`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `https://plus.google.com/`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, 服务, update, 更新, password, pin, cvv, otp, seed, install, overlay, chrome, security, verify, bank, loan, credit`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ui_pwd_hits 含 bank/webview/login 等字符串但无 HTML 资源与 URL，静态无法证实存在网页登录框，SG 门控无直接作用面。
- **落盘二进制精确校验**：`SHA-256 = a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//a6ed100ae42e4fda//a6ed100ae42e4fdabfd1b4c992762152bc4a11cc8e521b647b444c75bb7a9782.apk)

**实证复核摘要**：实测为无障碍服务与屏幕捕获能力并存的后台窃密样本，密码/银行类字符串仅为代码层命中，未见任何可静态证实的网页登录框或覆盖层页面。静态边界：基于清单与 dex 字符串扫描判读，覆盖层若为远端下发则超出静态可见范围。

**本地磁盘实测证据锚点**：
- SHA-256 与 MD 一致（a6ed100a…），447 个条目、单 classes.dex 约 7.27 MB，packer_hits 为空。
- a11y_and_perm_hits 命中 AccessibilityService、AccessibilityNodeInfo 与 MediaProjection，并申请 QUERY_ALL_PACKAGES；html_assets 与 urls 均为空。

**自查纠偏记录（较旧版报告修正项）**：
- MD 缺 taxonomy/parent/source 字段（flags E8-MISSING-TAXONOMY-FIELDS 等），元数据不完整
- 归类[密码框诱导]且 ui_pwd_hits 丰富，但 html_assets/urls 为空，网页登录框无静态证据
<!-- CLAUDE_AUDIT_END -->
