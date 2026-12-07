---
title: "[sample] TOASTAMIGO 伪装 Smart AppLocker 压栈全屏 GIF 遮罩与定向监听国产 OEM 启动器实测逆向（com.agomi.applocker / 79b0f540）"
type: sample-analysis
category: 高危权限诱导
family: TOASTAMIGO
platform: Android
sha256: 79b0f540de2b82075f42725e8ba8ccfc2748ff6f7826bff7920ce18904d14983
package: com.agomi.applocker
app_name: "Smart AppLocker"
target_sdk: 22
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] TOASTAMIGO伪装应用锁借全屏半透明遮罩与GIF动图覆盖设置页诱导无障碍劫持国产启动器.md"
tags: [sample-analysis, TOASTAMIGO, Android, A1无障碍诱导, 全屏半透明遮罩压栈, GIF动图教程, 国产OEM启动器监听, 按键过滤劫持, 拒权死循环, 真机UTG实测]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\TOASTAMIGO__79b0f540de.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\TOASTAMIGO__79b0f540de"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] TOASTAMIGO伪装应用锁借全屏半透明遮罩与GIF动图覆盖设置页诱导无障碍劫持国产启动器.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# 实测样本逆向剖析：TOASTAMIGO（`com.agomi.applocker` / `Smart AppLocker` / `79b0f540`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[TOASTAMIGO__79b0f540de.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/TOASTAMIGO__79b0f540de.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\TOASTAMIGO__79b0f540de.apk`)
> - 真机 UTG 与静态审计目录：[TOASTAMIGO__79b0f540de](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/TOASTAMIGO__79b0f540de) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\TOASTAMIGO__79b0f540de`)

> **核心归档结论**：本样本是趋势科技（Trend Micro）披露的 **TOASTAMIGO 无障碍单链武器化家族全明文源码 + 真机动态 UTG 双模实测样本**。它完整展示了「合法实用工具外衣 + 延迟触发 + 跳后压栈全屏 GIF 遮罩 + 精准收敛监听国产 OEM 启动器与系统安装器」的工程化诱导设计：冷启动进入应用列表 `800ms` 后弹出针对 Android 5.0+ 强行不可取消的 `Attention` 弹窗；点击 `Confirm` 跳转系统无障碍设置的同时，立刻在设置页上方压栈一层 `#aa000000` 全屏半透明 `TYPE_SYSTEM_ALERT` 遮罩并播放循环 GIF 动图教学（`pic_accessibility_guide`，纯图像规避文本审计）；服务名 `MyAccessibilityServiceTmp` 刻意用 `Tmp` 后缀伪装临时类，实则继承混淆省电模块基类并同时开启全窗口读取、按键过滤（`canRequestFilterKeyEvents`）且精准锁定 **小米、vivo、OPPO、三星桌面及系统安装器/应用商店**；真机拒权探针实证按 Deny 返回后 `+2.0s / +5.5s / +10.5s` 持续重弹诱导框并常驻 `AppLocker / 服务运行中` 通知施压。

---

## 一、样本元数据与定向 OEM 监听清单核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `79b0f540de2b82075f42725e8ba8ccfc2748ff6f7826bff7920ce18904d14983` |
| **家族 / 公开溯源** | TOASTAMIGO（Trend Micro Toast Overlay 攻击链研究；MalRadar `MR_098`） |
| **包名 / 静态可见性** | `com.agomi.applocker` / **`clear`（无加壳，全量诱导、遮罩与 GIF 教学逻辑源码可读）** |
| **桌面显示名 / 服务名** | `Smart AppLocker`（服务未设独立 `label`，系统列表沿用应用名维持工具形象） |
| **无障碍服务类名（混淆伪装）** | `com.goami.applocker.AppLocker.MyAccessibilityServiceTmp`（以 `Tmp` 伪装临时占位，实际继承捆绑省电木马基类 `com.luna.powersaver.gp.service.a`） |
| **系统设置说明（`android:description`）** | `The service for the purpose of Android 4.0.3 and above to lock apps easily.`（隐瞒按键过滤与安装器劫持） |
| **高危定向监听范围（`packageNames`）** | `com.miui.home`（小米）、`com.bbk.launcher2`（vivo）、`com.oppo.launcher`（OPPO）、`com.sec.android.app.launcher`（三星）、`com.umiplus.screenlock`、`com.android.vending`（Google Play）、`com.android.settings`（系统设置）、`com.android.packageinstaller`、`com.google.android.packageinstaller` |
| **静态能力与共现权限** | `canRetrieveWindowContent=True`、`canRequestFilterKeyEvents=True`、`typeAllMask`；共现 `SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`、`CAMERA` |

---

## 二、800ms 延迟触发 + 全屏 GIF 压栈覆盖全链路（静态 + 真机 UTG）

| 步骤 | 页面 / 组件 | 代码与真机锚点 | 实测界面行为与对抗细节 |
| --- | --- | --- | --- |
| **Step 1：工具主界面与 800ms 延时自检** | `ApplicationListActivity#onResume` → `k.a(..., 800L)` → `g()` | 启动后先渲染正常应用锁列表，800ms 后调用 `getEnabledAccessibilityServiceList(-1)` 检查自身服务；同时顶部常驻 `AppLocker / 服务运行中` 通知横幅。 | 用 800ms 短延时躲避「`onCreate` 0ms 瞬时直跳」静态/动态规则，并借常驻通知给用户造成「应用锁已经在运行、只需补开一个系统开关」的心理暗示。 |
| **Step 2：分版本不可取消 `Attention` 弹窗** | `ApplicationListActivity#f()` 构造自定义 Dialog `a.b` | 显式写入 `setCancelable(Build.VERSION.SDK_INT < 20)`，在所有现代 Android 机型上强制不可取消；真机 Step 1 捕获 `Attention` 弹窗（`4` 元素、`130` 字符，含 `Cancel` 与 `Confirm (id=btn_ok)`）。 | 以 `This device version is above Android 4.0.3` 制造伪系统兼容借口，引导前往 `Setting->AccessibilityService->App Locker`。 |
| **Step 3：跳设置瞬时压栈 `#aa000000` 全屏 GIF 遮罩** | `ApplicationListActivity#e()` → `startActivity(ACTION_ACCESSIBILITY_SETTINGS)` + `WindowManager.addView` | 发起跳转后立即叠加 `res/layout/hint_set_accessibility.xml`（`TYPE_SYSTEM_ALERT=2005`，宽高 `-1×-1`，`flags=526208`，半透明黑底 `#aa000000`），内嵌 `GifImageView` 以 `1000ms` 节拍循环播放 `pic_accessibility_guide` 无障碍开启示范动画，底部仅设 `Get It` 按钮关闭遮罩。 | **纯图动图教学绕过文本规则**：关键分步操作指示全部画在 GIF 动图帧里，DOM/XML 文本树上只能看到孤零零两个词 `Get It`。 |
| **Step 4：拒权回退死循环实证** | `ApplicationListActivity#onResume`（800ms 后重检 `g()`） | 真机在系统完全控制警告框点 `Deny` 并按 Back 返回列表页后，**`+2.0s / +5.5s / +10.5s` 探针均确认 `Attention` 弹窗被立即重启**（结论：`RELAUNCHED_LURE_DIALOG`），顶部 `AppLocker` 服务运行中通知全程不退。 | 只要用户未开启无障碍，每次切回应用 800ms 后必重新弹窗逼宫。 |

---

## 三、逐字诱骗话术档案（Verbatim Lures）

| 载体位置 | 语种 | 逐字原文（源码/真机核验） | 心理操控框架 |
| --- | --- | --- | --- |
| **主诱导弹窗（`strings.xml#L94-L95`）** | 英语 | Title: `Attention`<br>Message: `This device version is above Android 4.0.3 .Please Go Setting->AccessibilityService->App Locker and Open it.`（按钮：`Cancel` / `Confirm`） | **伪系统版本兼容性借口**：利用大多数用户不了解 Android 4.0.3 历史权限模型的知识不对称，将高危无障碍包装成「新系统锁应用必需配置」。 |
| **全屏半透明 GIF 遮罩按钮（`strings.xml#L183`）** | 英语 | `Get It`（核心引导步序全部封装在动图 `pic_accessibility_guide` 中） | 视觉引导压栈，剥离可读文本特征。 |
| **系统无障碍服务说明（`android:description`）** | 英语 | `The service for the purpose of Android 4.0.3 and above to lock apps easily.` | 借良性工具用途掩盖按键过滤与监听安装器/商店的真实恶意目标。 |
| **常驻顶部通知横幅（真机全流程）** | 英语 | `AppLocker` / 服务运行中 | **既成事实锚定（Fait Accompli）**：先在通知栏营造服务已正常运转的假象，降低开启无障碍时的戒备心。 |

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（定向安装器/OEM 桌面监听红线规则）**：
   - **切勿因 `packageNames` 非空而降低风险评分！** 本样本虽未全局通配，却精准枚举了 `com.android.packageinstaller`、`com.google.android.packageinstaller`、`com.android.vending`、`com.android.settings` 与小米/OPPO/vivo/三星桌面；**任何第三方工具类应用将系统安装器（`packageinstaller`）与系统设置（`settings`）列入无障碍监听白名单，本身即是极高危静默安装/防卸载铁证**。
   - **代码模式指纹**：`setCancelable(Build.VERSION.SDK_INT < 20)` + `startActivity(ACTION_ACCESSIBILITY_SETTINGS)` 紧跟 `WindowManager.addView`（全屏半透明 + `GifImageView`）。
2. **HSDR 高敏行为识别**：
   - 捕获 **`COERCE_OVERLAY_STACK_ON_SETTINGS`**：检测到非系统进程发起 `ACTION_ACCESSIBILITY_SETTINGS` 后 `≤ 1.5s` 内，向系统设置窗口之上压栈全屏半透明悬浮层（无论 `TYPE_SYSTEM_ALERT` 还是 `TYPE_APPLICATION_OVERLAY`），直接强行移除遮罩并告警。
3. **page-tagger 与 3B Agent 视觉协同**：
   - 当悬浮在系统设置页上方的异源遮罩仅含 `Get It` 等极短文本却包含大尺寸 `ImageView / GifImageView` 时，必须走端侧截屏视觉模型识别其「手指点击无障碍开关」引导画面，避免被纯图 GIF 教程绕过文本分类器。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 6,969,952 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 79b0f540de2b82075f42725e8ba8ccfc2748ff6f7826bff7920ce18904d14983` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//TOASTAMIGO__79b0f540de.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 6,969,952 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 6,969,952 字节），packer_hits 为空，AndroidManifest 声明 18 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS。
<!-- CLAUDE_AUDIT_END -->
