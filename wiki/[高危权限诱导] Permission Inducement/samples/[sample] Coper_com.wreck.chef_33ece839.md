---
sha256: 33ece8395604682f2c428a5b7a11e562b836f44f7b6fbb0caaa84bfa80d0c8ff
family: "Coper"
package: "com.wreck.chef / homeworkout.homewosrkouts.noequipment"
app_name: "Chrome"
track: 高危权限诱导
source: MalwareBazaar / 本机真机动态UTG实测
first_seen: "2024"
analyzed_at: 2026-12-06
analysis_depth: static_metadata_plus_beh_boundary
ui_self_check: "受害者安装伪装为「Chrome」的 Coper 木马（含动态反射加载加密 assets/yYnsu.json 变体与故意降级 targetSdk=28 拼写仿冒包名变体）后，在冷启动界面被逐字指令「Enable Accessibility Service • Find 'Chrome' • Set switch ON」死锁引导开启无障碍，进而触发银行覆盖层与短信拦截。"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\33ece8395604682f\\\\33ece8395604682f2c428a5b7a11e562b836f44f7b6fbb0caaa84bfa80d0c8ff.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\33ece8395604682f2c428a5b7a11e562b836f44f7b6fbb0caaa84bfa80d0c8ff.zip"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Coper__33ece83956"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] 本地实采样本按类统计与比例基线索引.md"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] 本地实采样本按类统计与比例基线索引.md"
deception_subtype: android_accessibility_abuse
attack_surface: ["android_accessibility", "sms_interception"]
coercion_mechanisms: ["manual_a11y_and_device_admin_activation"]
evasion_techniques: ["multilib_native_payload", "package_enumeration"]
solvable_layers: ["HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [深度样本剖析] Coper / 仿冒 Chrome 双变体（`com.wreck.chef` `33ece83956` 真机动态 UTG × `homeworkout.homewosrkouts.noequipment` `3eb051e277e7` 三重服务实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[33ece8395604682f2c428a5b7a11e562b836f44f7b6fbb0caaa84bfa80d0c8ff.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/33ece8395604682f/33ece8395604682f2c428a5b7a11e562b836f44f7b6fbb0caaa84bfa80d0c8ff.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\33ece8395604682f\33ece8395604682f2c428a5b7a11e562b836f44f7b6fbb0caaa84bfa80d0c8ff.apk`)
> - 加密归档包：[33ece8395604682f2c428a5b7a11e562b836f44f7b6fbb0caaa84bfa80d0c8ff.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/33ece8395604682f2c428a5b7a11e562b836f44f7b6fbb0caaa84bfa80d0c8ff.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\33ece8395604682f2c428a5b7a11e562b836f44f7b6fbb0caaa84bfa80d0c8ff.zip`，密码 `infected`)
> - 真机 UTG 与静态审计目录：[Coper__33ece83956](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Coper__33ece83956) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Coper__33ece83956`)

> **§4.4 界面诱骗一句话自检**：本剖析结合两份实测 `Coper`（仿冒 `Chrome`）在野包——① 经本机真机动态 UTG 复现的 `com.wreck.chef`（`33ece83956`）：冷启动反射解密 `assets/yYnsu.json` 注入二阶段 DEX，并在真机前台持续死锁展示 **`Enable Accessibility Service / • / Find 'Chrome' / Set switch ON`** 即使按 Back 拒权仍 10 秒锁定不放；② `3eb051e277e7`（拼写仿冒正版健身包名 `homewosrkouts`，AOSP 测试密钥签名，刻意降级 `targetSdk=28`），同时注册无障碍、设备管理器、通知监听三大服务并索取小米安全中心权限 `ACCESS_SECURITY_CENTER`。

## 一、双变体实测技术档案对比

| 维度 | 变体 A：`33ece83956`（动静合一真机 UTG 实测） | 变体 B：`3eb051e277e7`（高危权限全铺开实测） |
| :--- | :--- | :--- |
| **包名 / 显示名** | `com.wreck.chef` / `Chrome` | **`homeworkout.homewosrkouts.noequipment`**（多写一个 `s` 拼写仿冒热门健身 App）/ `Chrome` |
| **签名与 SDK 对抗** | 加密壳加载器 | **AOSP 公开测试密钥 `android@android.com`（`2008-02-29`）**；故意降级 **`targetSdk=28`** 绕过 Android 10–14 后台启动与受限设置限制 |
| **核心载荷隐藏机制** | 明文 `classes.dex` 零无障碍 Intent 调用点！在 `attachBaseContext` 经 `Haveragestep` + `Qfrostwild` 解密 `assets/yYnsu.json`（`156,869` B）写入 `getDir("onion")` 并通过 `carcorn()` 反射注入 `dexElements` | 直接在 Manifest 同时注册 **`AccessibilityService`**（`com.nameown12.p024l`）+ **`DeviceAdminReceiver`**（`p078p`）+ **`NotificationListenerService`**（`p092o`） |
| **特殊 OEM / 敏感权限** | 土耳其语无障碍描述“启用无障碍服务” | **`ACCESS_SECURITY_CENTER`**（探测/绕过小米安全中心）、**`ACCESS_SECURE_ELEMENT`**、`READ_SMS`/`RECEIVE_SMS`/`SEND_SMS`、`CALL_PHONE`、`QUERY_ALL_PACKAGES`、`WebView.addJavascriptInterface` |

## 二、真机离线动态 UTG 捕获的逐字诱骗文案与拒权死锁实证（`33ece83956`）

由于变体 A 在静态 DEX 中完全隐藏了 `ACTION_ACCESSIBILITY_SETTINGS` 调用点，通过离线真机动态跑测（`Coper__33ece83956`）成功复现其解密后的真实诱导界面与拒权探针结果：
- **第 6 步触发无障碍设置跳转**：`HOOK_A11Y_SETTINGS` → `com.android.settings.Settings$AccessibilitySettingsActivity`；
- **模拟用户按 Back 拒绝授权后的持续监控（+2.0s / +5.5s / +10.5s 连续三帧）**：
  > 始终停留在 `com.wreck.chef/com.elevator.p041j`，逐字文本锁定为：
  > **`Enable Accessibility Service`**
  > **`• Find 'Chrome'`**
  > **`Set switch ON`**
- **对抗特征**：拒绝开启后不提供任何“暂不使用”出口，直接展示手把手三步文字命令并反复催促找到伪装名 `'Chrome'` 打开开关；一旦获权即远程拉取针对拉美/欧洲银行的 HTML 覆盖层，结合键盘记录、禁用锁定与短信拦截盗刷。

## 三、端侧检测智能体落地判据

- **破解 `attachBaseContext` 反射注入 `dexElements` 的静态盲区**：`33ece83956` 证明单纯扫描明文 `classes.dex` 根本看不到 `ACTION_ACCESSIBILITY_SETTINGS`；必须依赖 **常驻 SG（拦截仿冒 `Chrome` 但包名非 `com.android.chrome` 且用 `android@android.com` 测试签/降级 `targetSdk=28`）+ 运行期 UTG 捕获「`Enable Accessibility Service / Find 'Chrome' / Set switch ON` + Back 拒权死锁」** 完成闭环拦截。
- **OEM 特权声明监控**：普通伪装浏览器却声明 `ACCESS_SECURITY_CENTER` + `NotificationListenerService` + `DeviceAdminReceiver` 构成强异常信号。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含 SG：实测 html_assets 为空，诱骗/覆盖层页面未以文本资产形式随包落地，SG 依赖的页面文本不可静态获取。
- **落盘二进制精确校验**：`SHA-256 = 33ece8395604682f2c428a5b7a11e562b836f44f7b6fbb0caaa84bfa80d0c8ff` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//33ece8395604682f//33ece8395604682f2c428a5b7a11e562b836f44f7b6fbb0caaa84bfa80d0c8ff.apk)

**实证复核摘要**：该 APK 静态确证为高权无障碍滥用木马（无障碍+设备管理员+短信拦截组合），但密码框/覆盖层形态缺乏包内证据，需以动态解包复核；证据链应重写为无障碍滥用口径，静态分析止于清单与 dex 字符串边界。

**本地磁盘实测证据锚点**：
- 实测 66 个条目、1 个 classes.dex 与四架构 libvixt.so，清单同时声明 BIND_ACCESSIBILITY_SERVICE、BIND_DEVICE_ADMIN 及 READ/RECEIVE/SEND_SMS 全套短信权限
- ui_pwd_hits 仅命中 password/login/signin/webview 字符串，html_assets 为空，未见任何可静态验证的覆盖层或钓鱼页面资源

**自查纠偏记录（较旧版报告修正项）**：
- 外部标记 CRED_NO_OVERLAY：分类为密码框诱导，但实测无 HTML 覆盖层资产，覆盖层 UI 仅见于 MD 的动态 UTG 自述，静态不可复核
- UI 字符串 password/login/signin/webview 仅说明含 WebView 登录框架，核心功能可能下沉到四架构 libvixt.so，静态已触行为边界
<!-- CLAUDE_AUDIT_END -->
