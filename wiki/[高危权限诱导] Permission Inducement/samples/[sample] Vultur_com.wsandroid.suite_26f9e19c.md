---
sha256: 26f9e19c2a82d2ed4d940c2ec535ff2aba8583ae3867502899a7790fe3628400
family: "Vultur"
package: "com.wsandroid.suite"
app_name: "McAfee Security"
track: 高危权限诱导
source: MalwareBazaar
first_seen: "2024-07-09 09:24:00"
analyzed_at: 2026-12-03
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\26f9e19c2a82d2ed\\\\26f9e19c2a82d2ed4d940c2ec535ff2aba8583ae3867502899a7790fe3628400.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\26f9e19c2a82d2ed4d940c2ec535ff2aba8583ae3867502899a7790fe3628400.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Vultur假McAfee与Xenomorph与Mandrake高危无障碍木马.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Vultur假McAfee与Xenomorph与Mandrake高危无障碍木马.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
attack_surface: ["android_remote_access_trojan", "vpn_service_abuse"]
coercion_mechanisms: ["security_brand_impersonation", "sideload_update_lure"]
evasion_techniques: ["obfs4_traffic_obfuscation", "sqlcipher_encrypted_storage"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [样本剖析] Vultur / com.wsandroid.suite（`26f9e19c2a82`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[26f9e19c2a82d2ed4d940c2ec535ff2aba8583ae3867502899a7790fe3628400.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/26f9e19c2a82d2ed/26f9e19c2a82d2ed4d940c2ec535ff2aba8583ae3867502899a7790fe3628400.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\26f9e19c2a82d2ed\26f9e19c2a82d2ed4d940c2ec535ff2aba8583ae3867502899a7790fe3628400.apk`)
> - 加密归档包：[26f9e19c2a82d2ed4d940c2ec535ff2aba8583ae3867502899a7790fe3628400.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/26f9e19c2a82d2ed4d940c2ec535ff2aba8583ae3867502899a7790fe3628400.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\26f9e19c2a82d2ed4d940c2ec535ff2aba8583ae3867502899a7790fe3628400.zip`，密码 `infected`)

- **主归属赛道**：高危权限诱导
- **MalwareBazaar 档案**：[https://bazaar.abuse.ch/sample/26f9e19c2a82d2ed4d940c2ec535ff2aba8583ae3867502899a7790fe3628400/](https://bazaar.abuse.ch/sample/26f9e19c2a82d2ed4d940c2ec535ff2aba8583ae3867502899a7790fe3628400/)
- **基础元数据**：文件名 `McAfee_Security.apk` | 体积 `58,457,910` B | 标签 `apk, signed, vultur` | 首次捕获 `2024-07-09 09:24:00`
- **包结构与壳层特征**：应用名 `McAfee Security` | `minSdk=24` / `targetSdk=30` | Flutter `libapp.so`=`False` | UniApp=`False` | 内置 WebView 资产=`True`

## 一、高危权限与无障碍/覆盖层风险面（共 22 项权限）
- `android.permission.FOREGROUND_SERVICE`
- `android.permission.QUERY_ALL_PACKAGES`
- `android.permission.REQUEST_INSTALL_PACKAGES`

- **是否注册无障碍服务/权限**：`False`
- **无障碍 XML 配置文件**：`无`

## 二、核心组件拓扑（Activities & Services）
### Activities（前 12 个）
- `com.mcafee.sb.view.SafeBrowsingSetup`
- `com.google.android.gms.common.api.GoogleApiActivity`
- `com.moengage.pushbase.activities.PushTracker`
- `com.moengage.pushbase.activities.PushClickDialogTracker`
- `com.moengage.integrationverifier.internal.IntegrationVerificationActivity`
- `com.android.mcafee.ui.framework.BaseActivity`
- `com.android.billingclient.api.ProxyBillingActivity`
- `com.mcafee.vpn_sdk.PermissionActivity`
- `com.exvpn.fastvpn.dp.CrashActivity`
- `com.tunnelbear.sdk.view.VpnPermissionActivity`

### Services（前 10 个）
- `com.moengage.pushamp.internal.PushAmpSyncJob`
- `com.google.firebase.components.ComponentDiscoveryService`
- `com.mcafee.android.broadcast.BroadcastDispacther`
- `com.mcafee.pps.messaging.GoogleFCMMessageReceiver`
- `com.mcafee.android.framework.EventPostponer`
- `com.google.android.datatransport.runtime.backends.TransportBackendDiscovery`
- `com.mcafee.vsm.ui.VSMService`
- `com.mcafee.vpn.VPNService`
- `com.mcafee.wifi.WifiService`
- `com.mcafee.sb.core.SafeBrowsingService`

## 三、提取的外部 C2 / 业务域名与诱骗关键词命中
### 外联 URL（过滤系统命名空间后前 15 条）
- `http://localhost/`
- `http://play.google.com/store/apps/details?id=`
- `http://shgw.router:8080/`
- `http://supportcontact.mcafee.com/guide-me/index.html?t=K`
- `http://wifiprotectcheck.mcafee.com/auth.html`
- `http://www.google.com`
- `http://xmlpull.org/v1/doc/features.html`
- `https://%s/%s/%s`
- `https://%sadrevenue.%s/api/v`
- `https://%sapp.%s`
- `https://%sars.%s/api/v1/android/validate_subscription`
- `https://%sattr.%s/api/v`
- `https://%sconversions.%s/api/v`
- `https://%sdlsdk.%s/v1.0/android/`
- `https://%sgcdsdk.%s/install_data/v4.0/`

- **疑似 TRC-20 地址**：`无`
- **诱骗语义关键词命中**：`accessibility, update, 更新, password, pin, cvv, otp, wallet, seed, install, overlay, chrome, security, verify, bank, loan, credit`

## 四、端侧检测智能体研判与关联模式
- 对应攻击模式归属：[[攻击模式与套路]]
- 后续深度分析建议：可将该解压样本 `26f9e19c2a82d2ed4d940c2ec535ff2aba8583ae3867502899a7790fe3628400.apk` 送入 `C:\my_huawei\APKAudit` 执行代码面深审或真机 UTG 跑测，回填 UI 诱导页面截图与状态转移链。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG（弱）：ui_pwd_hits 命中 password/login/credit_card/bank，资源层存在凭证类 UI 文本的命中面，但未见真实弹窗 UI 证据。
- **落盘二进制精确校验**：`SHA-256 = 26f9e19c2a82d2ed4d940c2ec535ff2aba8583ae3867502899a7790fe3628400` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//26f9e19c2a82d2ed//26f9e19c2a82d2ed4d940c2ec535ff2aba8583ae3867502899a7790fe3628400.apk)

**实证复核摘要**：实测为 58.5 MB、7 dex 并捆绑 OpenVPN/SQLCipher/obfs4 组件的 Android 载荷，清单具备 VPN 服务与广泛权限但无无障碍服务；按零无障碍投放器口径重分类，行为性结论仅达静态组件边界。

**本地磁盘实测证据锚点**：
- APK 58,457,910 字节，sha256 与 MD 一致；3161 条目、7 个 dex，含 libovpn3.so、libsqlcipher.so、libshapeshifter-obfs4.so、libmcs6.so 等原生库。
- 清单声明 REQUEST_INSTALL_PACKAGES、QUERY_ALL_PACKAGES、BIND_VPN_SERVICE、ACCESS_BACKGROUND_LOCATION、ACCESS_FINE_LOCATION 等权限；a11y 命中仅 AccessibilityNodeInfo，无 BIND_ACCESSIBILITY_SERVICE/AccessibilityService。

**自查纠偏记录（较旧版报告修正项）**：
- MD 将其定位为 Vultur McAfee Security 伪装的权限诱导样本，但清单无 BIND_ACCESSIBILITY_SERVICE/AccessibilityService，a11y 命中仅 AccessibilityNodeInfo（PERM_NO_A11Y），与“无障碍授权诱导”叙事不符。
- 样本捆绑 BIND_VPN_SERVICE、obfs4 与 SQLCipher 组件，更接近完整远控/投放载荷；ui_pwd_hits 的 bank/credit_card 仅为字符串命中，不能据此认定存在银行覆盖层 UI。
<!-- CLAUDE_AUDIT_END -->
