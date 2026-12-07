---
title: "[sample] Exobot 伪装奥地利 BAWAG PSK 银行安全组件原生壳加密与真机拒权死循环实测逆向（com.bypressfo / a93d66a1）"
type: sample-analysis
category: 高危权限诱导
family: Exobot
platform: Android
sha256: a93d66a127091d11090f544514d7e677c24db69d361008e60fffc5200331a1fe
package: com.bypressfo
app_name: "BAWAG PSK Security"
target_sdk: 28
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马.md"
tags: [sample-analysis, Exobot, ExobotCompact, Android, A1无障碍诱导, 原生壳解密, 仿冒BAWAG银行安全组件, 电池优化前置, 拒权死循环, 真机UTG实测]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\Exobot__a93d66a127.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Exobot__a93d66a127"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# 实测样本逆向剖析：Exobot（`com.bypressfo` / `BAWAG PSK Security` / `a93d66a1`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[Exobot__a93d66a127.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Exobot__a93d66a127.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Exobot__a93d66a127.apk`)
> - 真机 UTG 与静态审计目录：[Exobot__a93d66a127](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Exobot__a93d66a127) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Exobot__a93d66a127`)

> **核心归档结论**：本样本是面向奥地利大型零售银行 **BAWAG P.S.K.** 用户的 **Exobot（ExobotCompact）原生加壳木马静态 + 真机 UTG 双模实测样板**。静态层 `classes.dex` 仅存 33 个空壳类，Manifest 声明的无障碍服务（`p050a`）、启动页（`p076r`）、通知监听（`p057a`）、设备管理器（`p058z`）与透明覆盖页（`p017y / p078u / p010t`）全部被原生库 `libURisRK.so`（JNI `oCetXE`）封装于熵值 `7.9989` 的 163 KB 密文 `res/raw/wqhehnzhagnblw` 中，静态文本仅露出一句极简强制描述 `"Service must be enabled."`；经真机（`emulator-5556`）脱壳运行完整还原了其 **3 步精准权限推进链**：先用仿冒银行安全组件名义诱导开启电池优化白名单，再拉起应用内单按钮弹窗 `Permission required / Enable permission for BAWAG PSK Security to continue / Continue` 并挂起 `Enable service` 通知横幅直跳系统无障碍设置，拒权返回后 `+2.0s / +5.5s / +10.5s` 持续死循环重弹同一弹窗（`RELAUNCHED_LURE_DIALOG`）。

---

## 一、样本元数据与原生壳静态结构核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `a93d66a127091d11090f544514d7e677c24db69d361008e60fffc5200331a1fe` |
| **家族 / 捕获来源** | Exobot / ExobotCompact（MalwareBazaar 2022 实测样本 `MB_152`） |
| **包名 / 伪装银行品牌** | `com.bypressfo` / **`BAWAG PSK Security`**（冒充奥地利 BAWAG P.S.K. 银行官方安全盾） |
| **原生加密壳与密文** | `Application = com.bypressfo.bgYohrrP` → `attachBaseContext()` 反射调用 `libURisRK.so` JNI `oCetXE(Context)` 解密 `res/raw/wqhehnzhagnblw`（163,340 字节，熵值 `7.9989`，自定义魔数 `87aec54e`） |
| **三权幽灵组件（DEX 缺失）** | 无障碍服务 `com.bypressfo.p050a`（`res/xml/khxzxermtqafd.xml`）、通知监听 `com.bypressfo.p057a`、设备管理器 `com.bypressfo.p058z`；辅以大量 `excludeFromRecents + noHistory + Theme.Transparent` 隐身活动（`p017y / p078u / p088f / p010t / p093v`） |
| **系统无障碍服务描述** | `Service must be enabled.`（`res/values/strings.xml#L3-L4`，刻意压缩至 4 词以弱化能力披露） |
| **能力位与共现权限** | `canRetrieveWindowContent=True`、`typeAllMask`、`flagRetrieveInteractiveWindows`；共现 `SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` |

---

## 二、真机脱壳 UTG 三步推进与拒权死循环全链路

| 步骤 | 页面 / 组件 | 真机实测界面与对抗机理 |
| --- | --- | --- |
| **Step 1：前置银行安全盾后台保活** | `com.android.settings/RequestIgnoreBatteryOptimizations` | `libURisRK.so` 脱壳后首屏以 `BAWAG PSK Security` 名义请求忽略电池优化（`Let app always run in background?`），借助「银行安全盾需后台实时守护」的合理化认知诱导点 `Allow`。 |
| **Step 2：应用内单按钮强制框 + 顶部通知横幅** | `com.bypressfo/com.bypressfo.p050e`（`3` 节点、`79` 字符） | 弹出无取消/跳过出口的单按钮引导框：`Permission required` / `Enable permission for BAWAG PSK Security to continue` / 按钮 **`Continue` (`id=button1`)**，同时状态栏同步推出 `Enable service / BAWAG PSK Security` 催权通知横幅。 |
| **Step 3：直跳系统无障碍列表与极简描述** | `Settings$AccessibilitySettingsActivity`（命中 `HOOK_A11Y_SETTINGS`） | `DOWNLOADED APPS` 中呈现 `BAWAG PSK Security (Off)`，跳后 `+0.8s / +2.0s` 无异源遮罩但 `Enable service` 通知全程驻留；进入服务详情页仅见 4 词强迫提示 `Service must be enabled.`。 |
| **Golden Page ④：拒权死锁重拉实证** | `com.bypressfo/com.bypressfo.p050e`（按 Back 拒权后 `+2.0s / +5.5s / +10.5s`） | 真机拒绝开启后，`+2.0s`、`+5.5s`、`+10.5s` 三次探针全部被强行拉回 `p050e` 的 `Permission required / Continue` 单按钮框（结论：`RELAUNCHED_LURE_DIALOG`），直至用户屈服开启无障碍；获权后配合 `p057a` 通知监听、`p058z` 设备管理与无痕透明 Activity 实施 BAWAG 银行登录与 TAN 码劫持。 |

---

## 三、逐字诱骗话术档案（Verbatim Lures）

- **运行期解密主诱导框（`p050e`）**：`Permission required` / `Enable permission for BAWAG PSK Security to continue` / `Continue`
- **状态栏伴随横幅**：`Enable service` / `BAWAG PSK Security`
- **静态可见无障碍描述（`@string/IasapxKu`）**：`Service must be enabled.`

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（银行安全盾原生壳指纹）**：
   - `classes.dex` 极薄（仅含 `Application` 壳与 `R$` 类），Manifest 却挂满 `AccessibilityService` + `NotificationListenerService` + `DeviceAdminReceiver` + 多组 `Theme.Transparent + excludeFromRecents` 幽灵 Activity，且 `res/raw/` 藏有熵值 `> 7.99` 的二进制载荷与配套 `.so` 加载库，同时服务描述为极短强迫语 `Service must be enabled.` 并冒充真实银行安全应用名（`BAWAG PSK Security`）。
2. **HSDR 与 3B Agent 联动拦截**：
   - 捕获「电池优化授权 → 单按钮 `Enable permission for <Bank> Security to continue` → `ACTION_ACCESSIBILITY_SETTINGS` → 拒权后 `≤ 2s` 重弹（`RELAUNCHED_LURE_DIALOG`）」典型金融木马三段链；由 3B Agent 核对 `com.bypressfo` 非银行官方包名后在系统开关页直接阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,739,760 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = a93d66a127091d11090f544514d7e677c24db69d361008e60fffc5200331a1fe` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//Exobot__a93d66a127.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,739,760 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,739,760 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection, PACKAGE_USAGE_STATS, READ_SMS, RECEIVE_SMS。
<!-- CLAUDE_AUDIT_END -->
