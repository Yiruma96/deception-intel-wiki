---
title: "[sample] SpyMax（2025-03 巴西 Credito 样本）同时申请华为与 OPPO 厂商组件权限叠加三权全开与截图无障碍实测逆向（ec856bb2）"
type: sample-analysis
category: 高危权限诱导
family: SpyMax
platform: Android
sha256: ec856bb2a5c3359e06e672ca9effc7a22553b6ecc31936f378857c3390dd6b3d
package: build.ledear.ryeuy
app_name: "Credito"
target_sdk: 29
date_analyzed: 2026-12-06
parent_event: "../[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
attack_surface: Android_A1_A2_A8_TriplePrivilege_RAT
coercion_mechanisms: [dual_identity_split, sim_binding_lure, single_space_hidden_alias, disable_firewall_coercion]
evasion_techniques: [android_debug_cert, huawei_oppo_oplus_oem_perms, gresstr_word_salad_ml_poisoning, vpn_firewall_av_block]
solvable_layers: [SG, HSDR, page-tagger, 3B-Agent]
tags: [sample-analysis, SpyMax, SpyNote, Android, A1无障碍诱导, A2设备管理器, A8_VpnService防火墙, 华为OEM权限, OPPO权限, canTakeScreenshot, 巴西Caixa银行, 词表投毒, 2025样本]
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ec856bb2a5c3359e\\ec856bb2a5c3359e06e672ca9effc7a22553b6ecc31936f378857c3390dd6b3d.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\ec856bb2a5c3359e06e672ca9effc7a22553b6ecc31936f378857c3390dd6b3d.zip"
sample_on_disk: true
---

# 实测样本逆向剖析：SpyMax 2025-03 变体（`build.ledear.ryeuy` / `Credito` → `System Keyboard` / `ec856bb2`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[ec856bb2a5c3359e06e672ca9effc7a22553b6ecc31936f378857c3390dd6b3d.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/ec856bb2a5c3359e/ec856bb2a5c3359e06e672ca9effc7a22553b6ecc31936f378857c3390dd6b3d.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ec856bb2a5c3359e\ec856bb2a5c3359e06e672ca9effc7a22553b6ecc31936f378857c3390dd6b3d.apk`)
> - 加密归档包：[ec856bb2a5c3359e06e672ca9effc7a22553b6ecc31936f378857c3390dd6b3d.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/ec856bb2a5c3359e06e672ca9effc7a22553b6ecc31936f378857c3390dd6b3d.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ec856bb2a5c3359e06e672ca9effc7a22553b6ecc31936f378857c3390dd6b3d.zip`，密码 `infected`)

> **核心归档结论**：本样本是 **2025 年 3 月 31 日捕获的 SpyMax / SpyNote 高配全明文实测样板（15 项核心 DEX 恶意行为 API 全命中 + 162 条资源字符串）**，在「国产 OEM 定向绕过」与「三权全开」维度极具代表性：**① 单包同时声明华为（`com.huawei.permission.external_app_settings.USE_COMPONENT`）与 OPPO/OPLUS（`oplus.permission.OPLUS_COMPONENT_SAFE`、`oppo.permission.OPPO_COMPONENT_SAFE`）三项国产厂商专属组件权限**；**② 罕见集齐 `AccessibilityService`（含 `canTakeScreenshot="true"` 实时截屏能力、描述 `"Allow to continue 2025"`）+ `DeviceAdminReceiver`（`force-lock` + `wipe-data`）+ `VpnService`（`FirewallServices` 本地防火墙阻断安全软件通信）三大特权**；**③ 桌面伪装信贷应用 `Credito`，内部 `app_name` 却自称 `System Keyboard` 并预埋单空格隐藏别名 `FirstLauncherAlias (label=' ')`**；**④ 针对巴西 Caixa 银行（`hxxp://170.238.45.42/CAIXA/`）、Binance、Trust Wallet 与微信实施监控，并塞入上千词随机词典乱码 `GRESSTR` 投毒端侧文本分类模型**。

---

## 一、样本元数据与国产 OEM 权限实证

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `ec856bb2a5c3359e06e672ca9effc7a22553b6ecc31936f378857c3390dd6b3d` |
| **家族 / 首次捕获** | SpyMax / SpyNote（MalwareBazaar `2025-03-31 13:23:27`，`Credito.apk`，6,082,087 字节） |
| **包名 / 双轨伪装名** | `build.ledear.ryeuy` / 桌面 **`Credito`**，内部 `strings.xml#app_name` = **`System Keyboard`**，休眠单空格别名 `FirstLauncherAlias (label=" ", enabled="false")` |
| **签名证书（调试密钥）** | `CN=Android Debug, OU=Android, O=US, L=US, ST=US, C=US`（SHA-256: `1E:08:A9:03:AE:F9:C3:A7...`） |
| **国产 OEM 定向权限（关键发现）** | **`com.huawei.permission.external_app_settings.USE_COMPONENT`**、**`oplus.permission.OPLUS_COMPONENT_SAFE`**、**`oppo.permission.OPPO_COMPONENT_SAFE`** |
| **三大特权服务全齐** | ① `AccessibilityService`（`AccessService`，`res/xml-v22/accessdiecrip.xml`：`canRetrieveWindowContent=true`、`canPerformGestures=true`、**`canTakeScreenshot=true`**、`settingsActivity="spymax.stub7.activz.servziz.ClassGen12"`、描述 **`Allow to continue 2025`**）；<br>② `DeviceAdminReceiver`（`AdminReceiver`，`force-lock` + `wipe-data`）；<br>③ `VpnService`（`FirewallServices`） |
| **DEX 高危 API（15 项）** | `a11y_dispatch_gesture`、`a11y_find_by_id/text`、`a11y_global_action`、`a11y_window_content`、`type_accessibility_overlay`、`mediaprojection_capture`、`virtual_display`、`vpn_service_prepare`、`device_admin_lock`、`device_admin_wipe`、`default_sms_change`、`keyguard_pin_check`、`dynamic_dex_loader`、`webview_js_interface` |
| **攻击目标与 C2（已去活）** | `hxxp://170[.]238[.]45[.]42/CAIXA/`（巴西联邦储蓄银行）、`com.binance.dev`、`com.wallet.crypto.trustapp`、`com.tencent.mm`、`api.telegram.org/bot` |

---

## 二、多语种 SIM 绑定话术 + 三权全开 + 词表投毒攻击链剖析

1. **假信贷/换机 SIM 校验社工话术**：包内批量改写正规金融设备的换机核验字符串（将品牌占位符粗暴替换为 `Credito`），诱导受害者核对双卡 SIM 与短信收发能力（`"Couldn't verify Credito device"`, `"Something went wrong verifying Credito phone number by SMS"`, `"Click Here to Continue installing"`）。
2. **跨国 OEM 权限适配与防杀防火墙**：同时在 DEX 中内置多语种系统权限提示（俄语 `"Разрешить работу в фоновом режиме"`、葡语 `"Modificar configura..."` / `"Redefinir as configura..."`、英语 `"to Allow app, disable firewall first."`），利用华为/OPPO 厂商组件权限与无障碍自动点击放行后台保活，并启用 `FirewallServices`（A8 VPN）屏蔽杀毒软件或目标银行风控上报。
3. **无障碍实时截屏（`canTakeScreenshot=true`）+ `GRESSTR` 模型投毒**：在 Android 11+ 上无需弹窗申请 `MediaProjection` 即可直接通过无障碍服务静默截屏银行与币安/Trust Wallet 界面；同时在 `strings.xml#GRESSTR` 塞入超过 10 KB 的随机英文词+数字序列（`dpihbitww...75 swordtxj...77 ...`）稀释静态词袋特征，干扰基于 TF-IDF 的传统文本分类器。

---

## 三、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（面向华为/国产终端的高价值硬规则）**：
   - 非系统签名调试证书（`Android Debug`）APK 申请 **`com.huawei.permission.external_app_settings.USE_COMPONENT`** 或 **`oppo/oplus.COMPONENT_SAFE`** 且同时声明 `canTakeScreenshot=true` 无障碍 + `wipe-data` 设备管理 + `VpnService`，100% 零误报判黑。
   - **反模型投毒规则**：检测 `strings.xml` 中单条超长无句法词表垃圾串（如 `GRESSTR` 含数百个 `<word><random><odd_number>` 拼接词元）与 `settingsActivity="spymax.stub7.*"` 家族硬指纹。
2. **HSDR 与 3B Agent**：针对 `Allow to continue 2025` 极简空洞无障碍描述叠加 `Credito` / `System Keyboard` / 单空格别名三重身份分裂，在跳转无障碍页前直接阻断。
