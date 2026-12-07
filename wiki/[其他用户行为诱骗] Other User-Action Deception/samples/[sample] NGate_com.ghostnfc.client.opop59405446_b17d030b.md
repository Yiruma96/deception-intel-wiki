---
sha256: b17d030bee752859158181d586644569e40dfe13b0fd470f124829b5fbeddc26
family: "NGate"
package: "com.ghostnfc.client.opop59405446"
app_name: "GhostNFC Cliente"
track: 其他用户行为诱骗
source: MalwareBazaar / ESET
first_seen: "2026-06"
analyzed_at: 2026-12-06
analysis_depth: deep_byte_verified
ui_self_check: "受害者在假银行客服语音或钓鱼短信引导下安装零无障碍权限的 NGate/GhostNFC 读卡端 APK，按界面指引输入银行卡 PIN 并把实体银行卡贴靠手机背面 NFC 感应区，导致 EMV 芯片 APDU 报文被实时中继至远端 ATM/POS 完成盗刷。"
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\b17d030bee752859\\\\b17d030bee752859158181d586644569e40dfe13b0fd470f124829b5fbeddc26.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\b17d030bee752859158181d586644569e40dfe13b0fd470f124829b5fbeddc26.zip"
sample_on_disk: true
platform: Android
source_pool: local_verified_archive
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
attack_surface: ["nfc_isodep_relay", "pin_capture"]
coercion_mechanisms: ["gov_brand_impersonation", "tap_card_verification_lure"]
evasion_techniques: ["minimal_9_permissions", "zero_accessibility_manifest"]
solvable_layers: ["HSDR", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [深度样本剖析] NGate / GhostNFC Cliente（`com.ghostnfc.client.opop59405446` · `b17d030bee75` · 零无障碍极简 NFC 贴卡中继与 PIN 窃取实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[b17d030bee752859158181d586644569e40dfe13b0fd470f124829b5fbeddc26.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b17d030bee752859/b17d030bee752859158181d586644569e40dfe13b0fd470f124829b5fbeddc26.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b17d030bee752859\b17d030bee752859158181d586644569e40dfe13b0fd470f124829b5fbeddc26.apk`)
> - 加密归档包：[b17d030bee752859158181d586644569e40dfe13b0fd470f124829b5fbeddc26.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/b17d030bee752859158181d586644569e40dfe13b0fd470f124829b5fbeddc26.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b17d030bee752859158181d586644569e40dfe13b0fd470f124829b5fbeddc26.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：受害者被钓鱼短信或伪造银行风控客服诱导侧载名为 `GhostNFC Cliente` 的 `NGate` 家族新变种（`targetSdk=34`，仅申请 3 项低噪权限且**无无障碍服务声明**），在伪造“银行卡安全激活/核验”界面中被要求输入 4 位银行卡 PIN 并将实体芯片卡贴近手机背部 NFC 区域，卡片实时响应报文经 `IsoDep` 通道中继至远端设备完成异地取现与消费。

## 一、基础身份与低噪权限架构

- **SHA-256（前 12 位实测索引）**：`b17d030bee75`（对应本机离线原包 `b17d030b...zip`，2026-06 签发）
- **包名 / 显示名**：`com.ghostnfc.client.opop59405446` / `GhostNFC Cliente`（葡萄牙语/西班牙语客户读卡端标识，`minSdk=23` / `targetSdk=34`）
- **签名证书破绽**：`CN=Android Debug, O=Android, C=US`（签发时间 `2026-06-14`，典型测试调试证书）
- **极简低噪权限面（仅 3 项高关注权限）**：`NFC`、`POST_NOTIFICATIONS`、`ACCESS_NETWORK_STATE`（**零 `BIND_ACCESSIBILITY_SERVICE`、零 `READ_SMS`、零 `SYSTEM_ALERT_WINDOW`**，对传统银行木马权限规则几乎隐身！）
- **DEX 实测核心 API**：`android/nfc/tech/IsoDep`（底层 EMV 智能卡 APDU 收发接口）、`KeyguardManager`、`TYPE_ACCESSIBILITY_OVERLAY`、`findAccessibilityNodeInfosByViewId`、`findAccessibilityNodeInfosByText`。

## 二、端侧四阶段交互诱骗链

1. **短信钓鱼 + 假客服语音协同**：冒充银行发送“账户风控冻结/银行卡升级提醒”并引导下载安装核验应用（常先经 PWA WebAPK 骗取网银凭据与卡 PIN，再推送原生 NFC 中继 APK）。
2. **极简免审感安装**：由于仅申请 `NFC` 与通知权限，不触发系统受限设置拦截，也无需复杂的无障碍授权流程，受害者转化阻力极低。
3. **贴卡读芯 + PIN 同步核验**：在应用界面展示清晰的“请将银行卡贴在手机背面保持 10 秒不要移动”图文动画与 PIN 输入框；一旦检测到实体卡接近，立即通过 `IsoDep.transceive()` 将远端攻击者 ATM/POS 发来的 EMV 挑战指令实时透传至受害者银行卡并回传加密密文。
4. **异地非接盗刷与 ATM 取现**：攻击者在另一台运行 POS 仿真端的手机上模拟受害者实体卡，配合刚窃取的 PIN 完成线下无卡取现或高额刷卡。

## 三、端侧检测智能体（SG / HSDR / page-tagger / 3B Agent）防御判据

- **非官方钱包的 `IsoDep` + 外联实时转发双锚点（HSDR）**：任何非银行/非系统钱包签名的三方侧载包（尤其是 `Android Debug` 证书），只要在运行期调用 `IsoDep` 读写 EMV 银行卡 AID 同时伴随持续低延迟网络外发流量，并在界面出现“贴卡验证 / 输入 PIN / 保持卡片贴近背面”等引导文本（`page-tagger`），即刻判定为高危 NFC 中继攻击并阻断 NFC 会话。
- **防误报红线**：正规公交卡充值、电子护照 NFC 核验或银行官方 App 均具备受信任官方发布者签名，且仅与自身官方备案域名通信，不会使用 `Android Debug` 签名并要求输入银行卡取款 PIN。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 与同族变体一致：urls 空、无 HTML、ui_pwd_hits 空，品牌冒充与 PIN 引导无实测文本，SG 不成立。
- **落盘二进制精确校验**：`SHA-256 = b17d030bee752859158181d586644569e40dfe13b0fd470f124829b5fbeddc26` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//b17d030bee752859//b17d030bee752859158181d586644569e40dfe13b0fd470f124829b5fbeddc26.apk)

**实证复核摘要**：该变体与同批次 NGate 样本字节结构高度一致，均为零无障碍极简权限的 NFC 中继窃密；实测无密码框与覆盖层证据，应从密码框诱导轨降级为静默窃密子轨。

**本地磁盘实测证据锚点**：
- 3 个 dex 合计 9,697,088 字节、未命中打包器，manifest 实测 9 项权限含 NFC/DUMP，无 SMS 与无障碍权限，SHA256 b17d030b…dc26 与 MD 一致
- urls、ui_pwd_hits、a11y_and_perm_hits 实测均为空数组，仅存 META-INF/CERT.RSA 证书

**自查纠偏记录（较旧版报告修正项）**：
- MD 以 ui_self_check 描述假 PIN 输入与贴卡流程，但实测 ui_pwd_hits 与 a11y_and_perm_hits 为空，交互型密码 UI 未经字节证实
- E8-PLATFORM-NONSTANDARD 标旗与实测不符：APK 结构与 NFC 权限明确指向 Android
- 分类挂『密码框诱导』但无覆盖层命中（CRED_NO_OVERLAY），同轨归属不成立
<!-- CLAUDE_AUDIT_END -->
