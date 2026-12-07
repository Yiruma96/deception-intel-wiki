---
title: "[sample] BasBanke 零读屏权限借 TTS 语音播报与假 Google Informa 提示及伪 32% 省电遮罩诱导巴西网银窃密实测逆向（igr.manobom.inla / 0821c5c2）"
type: sample-analysis
category: 高危权限诱导
family: BasBanke
platform: Android
sha256: 0821c5c27d1ada3dcd1f57ebfee52cfeccec2857ef1ed73a04da40c40ec3acfe
package: igr.manobom.inla
app_name: "Quem te visitou"
target_sdk: 26
date_analyzed: 2026-12-06
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] BasBanke借社交媒体推广假优化工具上架商店窃取巴西网银凭据.md"
tags: [sample-analysis, BasBanke, Android, A1无障碍诱导, 密码框诱导, 零读屏权限覆盖层, TTS语音诱导, 冒充GoogleInforma, 假省电32%遮罩, 1秒定时器重跳, 真机UTG实测]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\无障碍权限诱导攻击\\\\datasets\\\\android\\\\样本库\\\\恶意样本\\\\basbanke__0821c5c27d.apk"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\basbanke__0821c5c27d"
sample_on_disk: true
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] BasBanke借社交媒体推广假优化工具上架商店窃取巴西网银凭据.md"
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
# 实测样本逆向剖析：BasBanke（`igr.manobom.inla` / `Quem te visitou` / `0821c5c2`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[basbanke__0821c5c27d.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/basbanke__0821c5c27d.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\basbanke__0821c5c27d.apk`)
> - 真机 UTG 与静态审计目录：[basbanke__0821c5c27d](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/basbanke__0821c5c27d) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\basbanke__0821c5c27d`)

> **核心归档结论**：本样本是拉美/巴西极具代表性的 **BasBanke 银行木马全明文 B4A 源码 + 真机动态 UTG 双证样板**，其最大研究价值在于击碎了一个常见静态检测误区——**「无障碍 XML 未声明 `canRetrieveWindowContent=True` 且未声明 `canPerformGestures=True` 就不算高危银行木马」**！实测发现该样本刻意把 `canRetrieveWindowContent` 与 `canPerformGestures` 全部置为 **`False`** 以大幅降低静态敏感能力评分，实际却只需监听全局窗口切换事件即可精准识别巴西各大网银 App 切至前台，随即通过 `SYSTEM_ALERT_WINDOW` 覆盖层窃取网银凭据；在诱导开启无障碍阶段，更祭出了罕见的 **「单按钮社交窥私诱饵（`Quem te visitou` 谁看过你主页）+ 绿字富文本路径弹窗 + 伪装 `Google Informa:` Toast + TTS 语音口头引导 + 1 秒 Timer 死循环重跳 + 获权后假系统『省电 32%』遮罩掩护与 `HOME/BACK` 反撤权」** 组合拳！

---

## 一、样本元数据与「零读屏能力位」规避配置核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `0821c5c27d1ada3dcd1f57ebfee52cfeccec2857ef1ed73a04da40c40ec3acfe` |
| **家族 / 公开溯源** | BasBanke（GBHackers 2019 巴西银行木马披露；MalRadar `MR_066`） |
| **包名 / 静态可见性** | `igr.manobom.inla` / **`clear`（B4A 开发，无加壳，全量 DEX、B4A 布局与文案明文可读）** |
| **桌面显示名 / 残余身份** | **`Quem te visitou`**（葡语「谁访问了你的主页」，配 Instagram 风格图标 `icone_instaaaa.jpg`；布局内另残留上一轮钓鱼改包标题 `"Outback Cupom"` 优惠券字样） |
| **无障碍服务配置（关键规避点）** | `.execucoes`（`res/xml-v13/teste2.xml`）：**`canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`**，但保留**全局通配监听**；描述取自 `strings.xml#descricao_brasil1`（宣称 `"Aplicativo oficial / Funcional em toda nossa rede"`） |
| **共现高危权限** | `SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`CAMERA` |

---

## 二、多模态（单按钮 + 富文本路径 + 伪 Google Toast + TTS 语音）诱导全链路

| 阶段 | 组件与源码锚点 | 实测诱导与防撤权手法剖析 |
| --- | --- | --- |
| **Step 1：社交窥私单按钮强制入口** | `igr.manobom.inla.main#_activity_create` 加载 `assets/pismaim.bal` | 借 Instagram 风格图标（`icone_instaaaa.jpg`）与「查看谁偷偷访问了你的主页」好奇心诱饵吸引安装；首屏无任何取消/跳过/浏览入口，仅有唯一主按钮 **`ATIVAR RECURSO`（激活功能）**。 |
| **Step 2：富文本路径指引框（无取消出口）** | `main#_label2_click` → `main#_vvvvvvvvvvvvvvvvv3()`（`Common.Msgbox` + `CSBuilder` 绿字居中） | 点击「激活功能」后弹出仅含确认键的原生对话框，用醒目绿色居中富文本明示完整系统路径 **`Configurações > Acessibilidade > <recurso>`**（服务名可由远端变量 `starter._vvv1` 动态替换）。 |
| **Step 3：伪造 `Google Informa:` Toast + TTS 语音播报 + 1 秒定时死循环** | `ACTION_ACCESSIBILITY_SETTINGS` 跳转 + `Toast` + Android `TTS` 引擎 + `onResume` / 1 秒 `Timer` | 跳转系统无障碍列表的同时，一方面弹出冒充 Google 官方系统通知的 **`Google Informa:`** Toast，另一方面**调用系统 TTS（文本转语音）直接用语音念出操作指引**，从视觉和听觉双通道降低中老年或分心用户的怀疑；若用户未开启即返回，`onResume` 与 **1 秒高频 Timer** 立刻死循环重拉设置页直至获权。 |
| **Step 4：假「省电 32%」系统优化遮罩掩护银行覆盖层** | `.execucoes`（无障碍服务）+ `SYSTEM_ALERT_WINDOW` | 获权后为打消用户疑虑并掩盖后台动作，先弹出伪造的系统省电优化提示 **`Economia de Energia / Bateria ... 32% de economia`**（电池省电 32%）；随后仅凭无障碍窗口切换事件监控巴西银行 App 启动，立刻叠加 `SYSTEM_ALERT_WINDOW` 伪造网银密码覆盖层窃取账密，并在用户试图撤权时触发 `GLOBAL_ACTION_HOME / BACK` 弹回拦截。 |

---

## 三、逐字诱骗话术档案（Verbatim Portuguese Lures）

| 载体位置 | 语种 | 逐字原文（源码 + 资源实测） | 社工心理机制 |
| --- | --- | --- | --- |
| **首屏唯一主按钮（`assets/pismaim.bal`）** | 巴西葡语 | `ATIVAR RECURSO`（应用名：`Quem te visitou`） | **社交好奇心钩子 + 单一行动按钮**：利用「查看访客」心理诱导点击激活。 |
| **绿字富文本路径弹窗（`main#_vvvvvvvvvvvvvvvvv3`）** | 巴西葡语 | `Configurações > Acessibilidade > <recurso>` | 明确标注三级设置路径，降低跳转后的操作流失率。 |
| **冒充 Google 系统播报前缀** | 巴西葡语 | `Google Informa:`（同步叠加 TTS 语音播报） | **权威听觉+视觉双重背书**：用「Google 通知您」包装恶意跳页与语音指令。 |
| **系统无障碍服务描述（`strings.xml#descricao_brasil1`）** | 巴西葡语 | `Aplicativo oficial / Funcional em toda nossa rede` | 自称「全网通用官方应用」，与实为个人自签 B4A 改包（含 `Outback Cupom` 残留）严重背离。 |
| **获权后假省电掩护遮罩** | 巴西葡语 | `Economia de Energia / Bateria ... 32% de economia` | **正向收益反馈安抚**：让受害者误以为开启权限真的换来了手机省电 32% 的正向效果。 |

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（修正「唯 `canRetrieveWindowContent=True` 论」的盲区！）**：
   - **关键规则校准**：本样本证明即使 `canRetrieveWindowContent=False` 且 `canPerformGestures=False`，只要 **全局通配 `AccessibilityService`（用于监听前台金融 App 包名切换）+ `SYSTEM_ALERT_WINDOW`（用于弹出银行登录覆盖层）** 共现，就足以构成完整的银行密码框钓鱼闭环！SG 引擎必须把 **`(全局无障碍事件监听 ∩ SYSTEM_ALERT_WINDOW)`** 同样列为高危银行木马组合，绝不能因能力位为 `False` 而放行。
   - **跨模态诱导指纹**：检测权限引导代码附近同时调用 `TextToSpeech`（TTS 语音引导）+ 冒充 `Google Informa` 字符串 + `1s` 定时重跳 `ACTION_ACCESSIBILITY_SETTINGS`。
2. **HSDR 与 3B Agent 防线**：
   - 当无障碍刚开启瞬间应用立即弹出「电池省电 XX% / 系统优化完成」浮层、随后在用户打开网银时触发 `SYSTEM_ALERT_WINDOW` 密码输入框时，HSDR 立即联动 3B Agent 阻断覆盖层并提示风险。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,190,348 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 0821c5c27d1ada3dcd1f57ebfee52cfeccec2857ef1ed73a04da40c40ec3acfe` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//无障碍权限诱导攻击//datasets//android//样本库//恶意样本//basbanke__0821c5c27d.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,190,348 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, READ_CONTACTS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,190,348 字节），packer_hits 为空，AndroidManifest 声明 34 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS。
<!-- CLAUDE_AUDIT_END -->
