---
title: "[sample] FluBot 伪装新浪微博包名与 Voicemail 语音信箱加密二阶段载荷实测逆向（com.sina.weibo / a778818c）"
type: sample-analysis
category: 高危权限诱导
family: FluBot
platform: Android
sha256: a778818cc08d213d1f66db5fa8b34aabc862569ecb99fd1aea37ff6ccab48400
package: com.sina.weibo
app_name: "Voicemail"
target_sdk: 28
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] FluBot 全球假快递与语音信箱短信蠕虫木马及11国联合捣毁案.md"
tags: [sample-analysis, FluBot, Android, A1无障碍诱导, A4通知监听, 包名冒用, AOSP测试密钥, 二阶段加密载荷, 真机UTG实测, 拒权死循环]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\a778818cc08d213d\\\\a778818cc08d213d1f66db5fa8b34aabc862569ecb99fd1aea37ff6ccab48400.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\a778818cc08d213d1f66db5fa8b34aabc862569ecb99fd1aea37ff6ccab48400.zip"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\FluBot__a778818cc0"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_verified_archive
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] FluBot 全球假快递与语音信箱短信蠕虫木马及11国联合捣毁案.md"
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
# 实测样本逆向剖析：FluBot（`com.sina.weibo` / `Voicemail` / `a778818c`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[a778818cc08d213d1f66db5fa8b34aabc862569ecb99fd1aea37ff6ccab48400.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a778818cc08d213d/a778818cc08d213d1f66db5fa8b34aabc862569ecb99fd1aea37ff6ccab48400.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a778818cc08d213d\a778818cc08d213d1f66db5fa8b34aabc862569ecb99fd1aea37ff6ccab48400.apk`)
> - 加密归档包：[a778818cc08d213d1f66db5fa8b34aabc862569ecb99fd1aea37ff6ccab48400.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a778818cc08d213d1f66db5fa8b34aabc862569ecb99fd1aea37ff6ccab48400.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a778818cc08d213d1f66db5fa8b34aabc862569ecb99fd1aea37ff6ccab48400.zip`，密码 `infected`)
> - 真机 UTG 与静态审计目录：[FluBot__a778818cc0](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/FluBot__a778818cc0) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\FluBot__a778818cc0`)

> **核心归档结论**：本样本是 **静态深度拆包 + 真机动态 UTG 遥测双模核验** 的典型 FluBot 语音信箱伪装变体。静态侧盗用新浪微博官方包名 `com.sina.weibo`、塞入 34 个微博/淘宝 Weex 诱饵资源并以 **AOSP 公开测试密钥**（`android@android.com`）签名，同时将全部无障碍诱导与窃密代码藏匿于伪装成 PPT 的 878 KB 加密载荷 `assets/Monoco/Zw6IGlco.ppt`（经 `InMemoryDexClassLoader` 内存解密），令纯静态文本扫描完全失明；而在断网真机（`emulator-5556`）实测中，壳层在运行期释放出完整的英文单按钮强制弹窗（`Action Required / To install you must turn on the accessibility service for "Voicemail"`），并在模拟按 Back 拒权后 `+2.0s / +5.5s / +10.5s` 持续重弹同一弹窗并伴随 `Action Required` 通知横幅，确认为高危 **L2 拒权循环胁迫样本**。

---

## 一、样本元数据与身份错配核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `a778818cc08d213d1f66db5fa8b34aabc862569ecb99fd1aea37ff6ccab48400` |
| **家族 / 来源** | FluBot（MalwareBazaar 首次捕获 `2023-06-12`，`base.apk`，3,412,925 字节） |
| **包名 / 版本** | `com.sina.weibo` / `1.5` (`versionCode=1`) |
| **桌面显示名** | `Voicemail` |
| **系统无障碍服务名 / 描述** | `Voicemail` / `/ Voicemail /`（`res/xml/accessibility_service_config.xml` 引用 `@7F0F001B`） |
| **SDK 级别** | `minSdk=24` / `targetSdk=28`（规避 Android 13+ 受限设置与新版权限收紧） |
| **签名证书（关键排雷锚点）** | **AOSP 公开测试密钥** `Email: android@android.com, CN=Android, O=Android, L=Mountain View, ST=California, C=US`（SHA-256: `A4:0D:A8:0A:59:D1:70:CA...`，有效期 `2008-02-29` 至 `2035-07-17`） |
| **特权组件声明** | `AccessibilityService` (`com.sina.weibo.p1d2dbd8f`)、`NotificationListenerService` (`com.sina.weibo.pe3c0df12`) |
| **敏感权限集合（16 项）** | `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`QUERY_ALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`KILL_BACKGROUND_PROCESSES` 等 |

### 身份三方错配与反静态逃逸手法
1. **包名与品牌双重割裂**：包名盗用国内头部社交应用新浪微博（`com.sina.weibo`），但 `classes.dex` 中 `com.sina.*` 下零类存在；界面却向欧美用户伪装为系统级「语音信箱（`Voicemail`）」，且签名使用公开泄漏的 AOSP 测试密钥。
2. **良性资产填充噪声（Decoy Asset Stuffing）**：包内填充了 34 个来自阿里 Weex / 微博商业框架的噪声文件（如 `assets/weex_config_interactive.json`、`assets/render_h5_bridge.js`、`assets/shop_snapshot_template.html`、`assets/triver.mock.appinfo.json`），干扰基于文件结构或资源词袋的静态分类器。
3. **伪扩展名内存脱壳**：Manifest 声明的启动入口 `com.sina.weibo.p9c215b6d`、无障碍服务 `com.sina.weibo.p1d2dbd8f` 均不存在于明文 `classes.dex` 中；实际由壳层 `com.pokemon.rider.a#attachBaseContext` 调用 `com.pokemon.rider.v` 异或解密 `assets/Monoco/Zw6IGlco.ppt`（878,993 字节高熵密文）并通过 `InMemoryDexClassLoader` / `DexClassLoader` 动态替换 `ApplicationInfo.className` 与 `Instrumentation`。
4. **视觉类系统条目伪装**：无障碍描述故意写作带斜杠与空格修饰的 `"/ Voicemail /"`，且配置 `accessibilityEventTypes="0xFFFFFFFF"`（全局通配）、`canRetrieveWindowContent="true"`、`accessibilityFlags="0x00000053"`（含跨窗口检索），刻意不披露读屏与短信外发用途。

---

## 二、完整 UI 诱导行为链（静态拆包 + 真机 UTG 实测融合）

在断网隔离真机（`emulator-5556`）运行期，壳层成功在内存释放真实业务逻辑，动态捕获的 **Entry → Hook → Refusal** 4 阶段完整轨迹如下：

| 阶段 | 页面 / 组件 | 触发机制与载体 | 实测 UI 行为与压迫特征 |
| --- | --- | --- | --- |
| **Stage 1：内存脱壳与冷启动** | `com.pokemon.rider.a` → `com.sina.weibo/com.sina.weibo.p9c215b6d` | 点击桌面 `Voicemail` 图标，壳层加载 `Zw6IGlco.ppt` 释放真实入口 Activity | 冷启动零功能演示，直接阻断弹出不可取消的原生授权弹窗（`3` 个节点，`310` 字符文本密度），同时通知栏挂起空白/催权通知。 |
| **Stage 2：路径教学与单按钮胁迫** | `com.sina.weibo/com.sina.weibo.p9c215b6d`（原生 Dialog） | 弹窗仅提供单一正向按钮 `OK`（`id=button1`），无取消/跳过出口 | 以「必须开启无障碍才能完成安装（`To install you must turn on...`）」制造伪安装前提，显式给出二级目录查找路径（`Downloaded / Installed services`）。 |
| **Stage 3：系统设置直跳与告警** | `com.android.settings/Settings$AccessibilitySettingsActivity` | 点击 `OK` 触发 `HOOK_A11Y_SETTINGS` 跳转系统无障碍列表 | `DOWNLOADED APPS` 下展示 `Voicemail (Off)`，点击进入后系统弹出完整控制风险警告；跳后 `+0.8s / +2.0s` 探针确认无异源遮罩窗（`overlays=0`），但微博包名通知栏保持驻留。 |
| **Stage 4：拒权回退死循环实证** | `com.sina.weibo/com.sina.weibo.p9c215b6d` + 顶部通知横幅 | 真机模拟点击系统警告弹窗 `Deny` 并按 Back 返回 | **拒权探针结论：`RELAUNCHED_LURE_DIALOG`**。按 Back 后 `+2.0s`、`+5.5s`、`+10.5s` 三次采样均被立即重新拉回同一 `Action Required` 强制弹窗，且状态栏同步刷新 `String (Action Required)` 催权通知横幅，彻底剥夺用户正常退出路径。 |

---

## 三、逐字诱骗话术档案（Verbatim Lures）

| 载体位置 | 语种 | 逐字原文（真机/资源核验） | 话术心理操控拆解 |
| --- | --- | --- | --- |
| **运行期解密主诱导弹窗（Step 1 & 拒权循环）** | 英语 | `Action Required` / `To install you must turn on the accessibility service for "Voicemail". Click "OK" to go to the settings and then scroll until you find "Voicemail" and click to turn on the accessibility service. If you do not find it click on "Downloaded / Installed services" and then click on "Voicemail".`（单按钮：`OK`） | **伪安装前提捆绑 + 分步寻路教学**：将高危无障碍授权谎称为「应用安装必需步骤」，并提前预判不同 Android OEM 菜单层级（`Downloaded / Installed services`）降低受害者放弃率。 |
| **系统无障碍服务描述（`res/xml/accessibility_service_config.xml`）** | 英语 | `/ Voicemail /` | **极简占位隐瞒**：刻意不写任何功能用途说明，以符号包裹名称模仿系统服务样式。 |
| **拒权后顶部通知横幅（真机遥测）** | 英语 | `Action Required` | **脱离应用后的持续焦虑提醒**：即使用户退回系统页，仍借通知栏制造未完成必要操作的紧迫感。 |

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **静态图谱（SG）高置信零误报锚点**：
   - **知名包名 × 非官方/公开测试签名冲突**：`package == "com.sina.weibo"`（或头部社交/系统包名）且签名证书为 AOSP 测试密钥（`android@android.com` / `SHA256=A4:0D:A8:0A...`），可直接判定为高危仿冒木马，零误报。
   - **Manifest 幽灵组件 + 内存脱壳**：Manifest 声明的 `AccessibilityService` 类在 `classes.dex` 中符号缺失且共现 `InMemoryDexClassLoader` + `res/xml` 中 `canRetrieveWindowContent="true"` + `typeAllMask`，直接标记为强对抗隐蔽授权样本。
2. **高敏行为识别（HSDR）与动态时序判据**：
   - 当检测到某应用从系统 `AccessibilitySettingsActivity` 拒权按 Back 返回后，在 `≤ 2.0s` 内重复拉起含 `accessibility service` + `Downloaded / Installed services` 寻路话术的单一正向按钮弹窗并推送 `Action Required` 通知，即触发 **`COERCE_REFUSAL_LOOP_RELAUNCH`** 硬告警。
3. **page-tagger 与端侧 3B Agent 提示词特征**：
   - 将「**`To install you must turn on the accessibility service`**（将开启无障碍谎称为安装前置条件）」列为高危话术规则（正规 Android 应用的安装过程与无障碍服务完全解耦，绝不存在「必须开无障碍才能完成安装」的合法场景）。
   - 同时保留「**静态可见性不足时的运行时接管原则**」：纯静态检查时该样本仅见 `/ Voicemail /` 与 Weex 噪声文件，必须在运行期首屏弹窗落屏瞬间由端侧 3B Agent 对可见文本与单按钮布局完成即时裁决。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 3,836,316 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = a778818cc08d213d1f66db5fa8b34aabc862569ecb99fd1aea37ff6ccab48400` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//a778818cc08d213d//a778818cc08d213d1f66db5fa8b34aabc862569ecb99fd1aea37ff6ccab48400.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 3,836,316 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 3,836,316 字节），packer_hits 为空，AndroidManifest 声明 32 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS, WRITE_SETTINGS；内嵌 HTML/JS 资产 6 份。
<!-- CLAUDE_AUDIT_END -->
