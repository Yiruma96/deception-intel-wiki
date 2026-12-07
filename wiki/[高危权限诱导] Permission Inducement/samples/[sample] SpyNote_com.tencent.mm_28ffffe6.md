---
sha256: 28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec
family: "SpyNote"
package: "com.tencent.mm"
app_name: "NextGen mParivahan"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2026-11-19 21:30:06"
analyzed_at: 2026-12-03
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\28ffffe619b6ad1f\\\\28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec.zip"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\03_未跑通_仅静态审计\\SpyNote__28ffffe619"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: static_metadata_plus_beh_boundary
attack_surface: ["android_accessibility_service", "device_admin_elevation"]
coercion_mechanisms: ["accessibility_permission_abuse", "permission_overreach"]
evasion_techniques: ["package_masquerade", "zero_dex_uninspectable"]
solvable_layers: ["HSDR"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [样本剖析] SpyNote / com.tencent.mm（`28ffffe619b6`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/28ffffe619b6ad1f/28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\28ffffe619b6ad1f\28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec.apk`)
> - 加密归档包：[28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec.zip`，密码 `infected`)
> - 真机 UTG 与静态审计目录：[SpyNote__28ffffe619](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/03_%E6%9C%AA%E8%B7%91%E9%80%9A_%E4%BB%85%E9%9D%99%E6%80%81%E5%AE%A1%E8%AE%A1/SpyNote__28ffffe619) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\SpyNote__28ffffe619`)

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec/](https://bazaar.abuse.ch/sample/28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec/)
- **基础元数据**：文件名 `3d90fc1fc22b1949e542eb6422af7b15.apk` | 体积 `3,623,491` B | 标签 `apk, Spynote` | 首次捕获 `2026-11-19 21:30:06`
- **包结构与壳层特征**：应用名 `NextGen mParivahan` | `minSdk=21` / `targetSdk=29` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`False`

## 一、高危权限与无障碍/覆盖层风险面（共 31 项权限）
- `android.permission.CALL_PHONE`
- `android.permission.CAMERA`
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.READ_CONTACTS`
- `android.permission.READ_SMS`
- `android.permission.RECORD_AUDIO`
- `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
- `android.permission.REQUEST_INSTALL_PACKAGES`
- `android.permission.SEND_SMS`
- `android.permission.SYSTEM_ALERT_WINDOW`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6kYlJO67`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6bxqkG55`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6XVLHn31`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6utYfS119`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6kaIad128`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6CYdNZ140`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6uMxDX120`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6druGV111`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6CWhPr69`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6fFmxI93`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6ocDMs94`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6KosYj109`

### Services（前 10 个）
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6dRFVL76`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6nSsAP24`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6icJWw90`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6NVnDQ28`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6zrxWI48`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6yVghL62`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6sltWG132`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6aEgDk72`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6njgBS74`
- `com.tencent.xyuoexeixbmkhdiuwzzlkywraiijxbakemzouyxxqvwoqzzkwd2.ujbuxlwemwmejnfvhvumwzemklwolnrhcpffedvodubensvuhx6eVKQk35`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- 未直接提取到明文外联 URL（可能加密或存于原生 SO）

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`update, pin, wallet, install, overlay, chrome, security, verify, bank, credit`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — ui_pwd_hits 为空，无任何 UI 密码框或登录框文本证据，SG 不成立。
- **落盘二进制精确校验**：`SHA-256 = 28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//28ffffe619b6ad1f//28ffffe619b6ad1f6e023d90ee5e630b3a59cfb33179836e82a6c9fb729a10ec.apk)

**实证复核摘要**：静态元数据证实其为具备无障碍服务、设备管理员与短信能力的高危 APK，符合权限诱导主轨；代码层因 dex_count=0 不可读，冒充对象与运行期行为仅有 MD 记述，结论限定在清单证据边界内。

**本地磁盘实测证据锚点**：
- a11y_and_perm_hits 含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService，并叠加 BIND_DEVICE_ADMIN、SYSTEM_ALERT_WINDOW、READ_SMS/SEND_SMS
- manifest_permissions 另含 BIND_VPN_SERVICE、BIND_INPUT_METHOD、REQUEST_INSTALL_PACKAGES、DISABLE_KEYGUARD 等；实测 435 条目、dex_count=0、无 so 文件

**自查纠偏记录（较旧版报告修正项）**：
- app_name『NextGen mParivahan』与包名 com.tencent.mm 相冲突，该 app_name 仅见于 MD，ground_truth 未给出该字段
- BIND_VPN_SERVICE、BIND_INPUT_METHOD 等高危能力仅由清单声明体现，dex_count=0 无法验证是否真实启用
<!-- CLAUDE_AUDIT_END -->
