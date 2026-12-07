---
title: "[sample] Lucy 伪装 Video Player 借 35 重换行挤出系统警告与俄语视频优化拒权死循环实测逆向（gcoojdprtw / 05bbe418）"
type: sample-analysis
category: 高危权限诱导
family: Lucy
platform: Android
sha256: 05bbe4182b890c91ff96ef7bf39e5dd94feae83d5067ccdc9703a05278b9983d
package: gcoojdprtw.tsqrstjtdi.crwrnqoqur
app_name: "Video Player"
target_sdk: 26
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Lucy移动端DaaS勒索投递器借35重换行挤出警告与伪视频优化诱导无障碍自授权.md"
tags: [sample-analysis, Lucy, Android, A1无障碍诱导, 35重换行挤出警告, 良性长文稀释描述, JobScheduler延迟拉起, 拒权死循环, 真机UTG实测]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\Lucy__05bbe4182b.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Lucy__05bbe4182b"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Lucy移动端DaaS勒索投递器借35重换行挤出警告与伪视频优化诱导无障碍自授权.md"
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
# 实测样本逆向剖析：Lucy（`gcoojdprtw.tsqrstjtdi.crwrnqoqur` / `Video Player` / `05bbe418`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[Lucy__05bbe4182b.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Lucy__05bbe4182b.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Lucy__05bbe4182b.apk`)
> - 真机 UTG 与静态审计目录：[Lucy__05bbe4182b](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Lucy__05bbe4182b) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Lucy__05bbe4182b`)

> **核心归档结论**：本样本是 Check Point 曝光的 **Lucy 移动端 DaaS 投递/勒索木马全明文源码 + 真机动态 UTG 双模实测标杆**。样本冷启动即自禁用桌面图标并通过 `JobScheduler` 延迟 5 秒拉起不可取消的俄语 `AlertDialog`（`Внимание` / 谎称必须启用 `Android Video Optimization` 视频流优化才能继续看视频），仅留单一 `OK` 按钮直跳系统无障碍设置页，且在真机拒权探针中实证 `+2.0s / +5.5s / +10.5s` 持续死循环重弹（`RELAUNCHED_LURE_DIALOG`）。其最具研究价值的界面对抗技巧在于 **「35+ 连续换行符服务名挤出警告 + 500 字符开源播放器科普长文稀释描述」**：将系统无障碍服务名设为 `"Android Video Optimization \n\n\n...(35重换行)..."`，在物理渲染层直接将 Android 原生高危控制风险提示挤出弹窗可视区，获权后自动调用 `performAction` / `dispatchGesture` 点击放行悬浮窗及后续权限。

---

## 一、样本元数据与视觉挤出配置核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `05bbe4182b890c91ff96ef7bf39e5dd94feae83d5067ccdc9703a05278b9983d` |
| **家族 / 公开溯源** | Lucy（Check Point 2020 报告实测样本；MalRadar `MR_003`） |
| **包名 / 静态可见性** | `gcoojdprtw.tsqrstjtdi.crwrnqoqur` / **`clear`（无加壳、无密文，完整诱导与自动点击逻辑全明文）** |
| **桌面显示名 / 入口标签** | `Video Player`（启动入口 `orohspqojr` 标记为 `ReqPerm`） |
| **无障碍服务类名** | `gcoojdprtw.tsqrstjtdi.crwrnqoqur.tfpnnoqcrp` |
| **视觉挤出型服务名（原始实测）** | `"Android Video Optimization \n\n\n\n\n\n\n\n\n \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n."`（35 个以上换行符 + 末尾句点 `.` 防止系统 `trim()` 裁掉尾部空白！） |
| **无障碍能力与声明错配** | `canRetrieveWindowContent=True`、`isAccessibilityTool=False`、全局通配监听；**XML 刻意未声明 `canPerformGestures`，但 DEX 内实际包含 `dispatchGesture` 自动手势点击代码** |
| **共现高危权限** | `SYSTEM_ALERT_WINDOW`（极简清单，降低安装期静态告警分） |

---

## 二、从「自隐身延迟唤醒」到「拒权死循环」完整 UI 行为链（静态 + 真机 UTG）

| 步骤 | 页面 / 组件 | 源码与真机触发锚点 | 实测界面行为与压迫特征 |
| --- | --- | --- | --- |
| **Step 1：冷启动自禁桌面图标与 5 秒延迟** | `orohspqojr#onCreate` → `a()` → `c.a(context)` | 调用 `setComponentEnabledSetting(DISABLED)` 瞬间藏匿桌面图标，同时通过 `JobScheduler` 注册 5 秒延迟持久化任务。 | 受害者点击 `Video Player` 后未见播放器主界面，应用随即在桌面消失，切断事后直接卸载路径。 |
| **Step 2：不可取消单按钮俄语故障弹窗** | `xqbbbwdsrq`（承载 `AlertDialog`，低版本设 `TYPE_SYSTEM_ALERT=2010`） | 真机 Step 2 捕获：`3` 个控件、`155` 字符，标题 `Внимание`、唯一按钮 `OK`（`id=button1`），`setCancelable(false)` 锁死返回键与外部点击。 | 谎称「为了继续观看视频文件，必须启用 Android Video Optimization（视频流优化）」，精准利用用户看视频的即时期待。 |
| **Step 3：直跳系统无障碍与 35 重换行挤出** | `xqbbbwdsrq$1#onClick` → `Settings$AccessibilitySettingsActivity` | `startActivityForResult(Intent("android.settings.ACCESSIBILITY_SETTINGS").addFlags(8388608), 0)`；真机 Step 3 捕获 `DOWNLOADED APPS` 仅剩 `7` 个可见节点（**长空白服务名把下方其他系统服务条目大幅撑开挤出屏幕！**）。 | 服务详情页叠加 500 字符「开源视频播放器免授权费、补丁及时」的良性科普文章，彻底淹没普通用户对高危读屏与代点权限的注意力。 |
| **Step 4：真机拒权死循环实证** | `xqbbbwdsrq#onActivityResult` + `CLOSE_SYSTEM_DIALOGS` 接收器 + `tfpnnoqcrp.a()` | 真机在系统完全控制警告框点 `Deny` 按 Back 后，**`+2.0s / +5.5s / +10.5s` 三次采样均被立即重拉回同一俄语 `Внимание` 弹窗**（探针结论：`RELAUNCHED_LURE_DIALOG`）。 | 即使按 Home 键触发 `CLOSE_SYSTEM_DIALOGS` 暂时关闭弹窗，后台常驻服务仍会反复唤醒，绝不提供跳过或降级播放模式。 |
| **Step 5：获权后自动点击放行与 DaaS 落地** | `tfpnnoqcrp#onServiceConnected` | 一旦连上无障碍立即置位 `b=true` 自毁诱导弹窗，并查找系统弹窗中的 `ALLOW` / `OK` 节点自动点击授权悬浮窗与二阶段勒索/远控包安装。 | 实现从单个 `SYSTEM_ALERT_WINDOW` 极简壳向全权勒索锁屏木马的无感升级。 |

---

## 三、逐字诱骗话术与视觉挤出文本档案（Verbatim Lures）

| 位置 | 语种 | 逐字原文（源码/真机核验） | 操控与对抗解析 |
| --- | --- | --- | --- |
| **不可取消主诱导弹窗（`strings.xml: Attention, Activate_Access`）** | 俄语 | Title: `Внимание`<br>Message: `Для того что бы продолжить просмотр видео файла, нужно включить Android Video Optimization (потоковую оптимизацию видео), пожалуйста включите ее.`<br>Button: `OK` | **功能前置绑架 + 伪系统优化名**：编造根本不存在的 `Android Video Optimization`（视频流优化）系统模块，诱导视频观看者顺手授权。 |
| **服务名视觉挤出串（Manifest / `strings.xml`）** | 英语 + 空白控制 | `Android Video Optimization \n\n\n...(35+换行)... .` | 尾部锚定一个句点 `.` 是极精明的工程对抗细节——专门防止 Android `TextView` 或 XML 解析器裁剪末尾连续换行符，强制把系统警告顶出视口。 |
| **良性科普稀释描述（`android:description`）** | 英语 | `Android Optimization must be enable, for play video in your phone. Video player offer some advantages over players developed with proprietary software. Many businesses and individual users prefer to go the open source route as it does away with the procurement barrier... open source video players are free to use without licensing fees and cumbersome, contracts...` | **语义稀释攻击（Semantic Dilution）**：在系统无障碍说明栏塞满开源软件优点长文，制造权威合规错觉并掩盖读屏能力。 |

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（零误报硬规则：专杀空白换行挤出）**：
   - 凡 `AccessibilityService` 或 `Application` 的 `android:label` 包含 **`≥ 2` 个换行符 `\n`（尤其是末尾带 `.` 或标点防裁剪锚点）**，直接 100% 判黑，不存在任何合法应用需要在系统服务标题中塞入数十个换行符。
   - 配合「冷启动 `onCreate` 立即 `setComponentEnabledSetting(DISABLED)` + `JobScheduler` 延迟拉起 `setCancelable(false)` 弹窗 + `android:description` 长度异常（`> 400` 字符却零提及无障碍辅助功能）」构成多重静态高置信锚点。
2. **HSDR 高敏行为识别**：
   - 监测 `onActivityResult` 在从 `AccessibilitySettingsActivity` 返回后的 `≤ 2s` 内反复重弹同一单按钮 `AlertDialog`（`RELAUNCHED_LURE_DIALOG`），且同时注册 `ACTION_CLOSE_SYSTEM_DIALOGS` 捕获 Home/最近任务逃逸动作。
3. **page-tagger 与 3B Agent**：
   - 将 **「视频播放需要开启 `Video Optimization` / 无障碍服务」** 纳入典型伪功能借口库；同时在系统无障碍列表页监测到单条服务项的高度异常拉伸（使整页可见节点数骤降至 `7` 个以下）时，立即触发视觉异常阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 164,460 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 05bbe4182b890c91ff96ef7bf39e5dd94feae83d5067ccdc9703a05278b9983d` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//Lucy__05bbe4182b.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 164,460 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW, dispatchGesture，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 164,460 字节），packer_hits 为空，AndroidManifest 声明 13 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW, dispatchGesture。
<!-- CLAUDE_AUDIT_END -->
