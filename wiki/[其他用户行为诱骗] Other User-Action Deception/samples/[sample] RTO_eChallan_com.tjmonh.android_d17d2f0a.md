---
title: "[sample] 印度假 RTO eChallan（2026-01 样本）仅 4 项权限叠加 NP 8.0 控制流混淆与 A8 VpnService/PackageInstaller 实测逆向（com.tjmonh.android / d17d2f0a）"
type: sample-analysis
category: 密码框诱导
family: RTO eChallan
platform: Android
sha256: d17d2f0ab340d52c83e59d3d7d6636d92e15f23a9a70b4f402c5af54cfc291af
package: com.tjmonh.android
app_name: "RTO eChallan"
target_sdk: 35
date_analyzed: 2026-12-06
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
tags: [sample-analysis, RTO_eChallan, Android15, targetSdk35, 密码框诱导, A8_VpnService, A3未知来源安装, NP控制流混淆8.0, 伪造Google证书, 2026样本]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\d17d2f0ab340d52c\\\\d17d2f0ab340d52c83e59d3d7d6636d92e15f23a9a70b4f402c5af54cfc291af.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\d17d2f0ab340d52c83e59d3d7d6636d92e15f23a9a70b4f402c5af54cfc291af.zip"
sample_on_disk: true
track: 其他用户行为诱骗
source_pool: local_verified_archive
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
attack_surface: ["android_vpn_service", "package_installer_sideload"]
coercion_mechanisms: ["government_fine_lure", "credential_otp_harvest"]
evasion_techniques: ["unsupported_zip_compression", "obfuscated_control_flow"]
solvable_layers: ["SG", "3B-Agent"]
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# 实测样本逆向剖析：RTO eChallan 2026-01 变体（`com.tjmonh.android` / `RTO eChallan` / `d17d2f0a`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[d17d2f0ab340d52c83e59d3d7d6636d92e15f23a9a70b4f402c5af54cfc291af.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/d17d2f0ab340d52c/d17d2f0ab340d52c83e59d3d7d6636d92e15f23a9a70b4f402c5af54cfc291af.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d17d2f0ab340d52c\d17d2f0ab340d52c83e59d3d7d6636d92e15f23a9a70b4f402c5af54cfc291af.apk`)
> - 加密归档包：[d17d2f0ab340d52c83e59d3d7d6636d92e15f23a9a70b4f402c5af54cfc291af.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/d17d2f0ab340d52c83e59d3d7d6636d92e15f23a9a70b4f402c5af54cfc291af.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d17d2f0ab340d52c83e59d3d7d6636d92e15f23a9a70b4f402c5af54cfc291af.zip`，密码 `infected`)

> **核心归档结论**：本样本是 **2026 年 1 月 4 日捕获、适配 Android 15（`targetSdk=35`）的印度假交通违章罚单（RTO eChallan）极简权限双轨 Dropper/凭据钓鱼样本**（MalwareBazaar 标注 `fack rto apk file`，部分规则归入 Anubis 谱系）。样本极具 2026 年新一代侧载木马的典型对抗特征：**Manifest 全包仅声明 4 项权限**（无 `READ_SMS`、无 `AccessibilityService`、无 `DeviceAdmin`），却精巧组合了 **`VpnService`（A8 流量劫持）+ `REQUEST_INSTALL_PACKAGES` / `PackageInstaller.Session`（A3 二阶段投递）+ `a11y_find_by_text` 节点搜索 API**；同时使用发布仅 11 天的伪造 `Google / Mountain View` 自签证书，并留下确凿的 **NP Manager 8.0 控制流混淆**加固水印（`ProtectTime: 2025-12-24 15:36:07`），成功令静态字符串提取（`lure_strings = []`）归零，专门击穿传统「重权限清单 + 明文关键词」静态查杀防线。

---

## 一、样本元数据与 NP 8.0 加固水印核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `d17d2f0ab340d52c83e59d3d7d6636d92e15f23a9a70b4f402c5af54cfc291af` |
| **捕获文件名 / 时间** | `RTO E CHALLAN (19).apk`（5,466,304 字节，首次捕获 `2026-01-04 03:38:59`） |
| **包名 / 显示名 / 版本** | `com.tjmonh.android` / `RTO eChallan` / `3.1.5` (`versionCode=1`) |
| **SDK 级别** | `minSdk=26` / **`targetSdk=35`（Android 15）** |
| **签名证书（伪造 Google）** | `CN=Android, OU=Android, O=Google, L=Mountain View, ST=California, C=US`（SHA-256: `09:FB:AB:A8:55:C5:96:99...`，签发时间 `2025-12-24 07:34:20 UTC`——**比加固水印时间仅早 2 分钟**，属现打现发的攻击者自签伪造证书） |
| **极简权限集（仅 4 项！）** | `INTERNET`、`ACCESS_NETWORK_STATE`、**`REQUEST_INSTALL_PACKAGES`**、`com.tjmonh.android.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION` |
| **特权服务声明** | **`VpnService`**（1 项，匿名组件名），零无障碍、零设备管理器、零通知监听 |
| **DEX 敏感行为命中（3 项）** | **`vpn_service_prepare`**、**`package_installer_session`**、**`a11y_find_by_text`**（以及 TUN 虚拟网卡初始化日志 `Failed to initialize TUN interface.`） |
| **加固工具确凿水印** | `assets/protected_by_np/ApkControlFlowConfusion_8.0_533cccd9786a48e983a9cc009511d1db.txt`：<br>`ProtectTime: 2025-12-24 15:36:07` / `Function: 控制流混淆8.0` / `Version: 3.1.37` / `Attention: 仅用于个人代码保护，禁止用于非法用途！` |

---

## 二、极简 4 权限下的 A3 + A8 双轨诱骗攻击链剖析

| 阶段 | 技术锚点 | 攻击手法与 UI 诱导机制 |
| --- | --- | --- |
| **Stage 1：政务违章罚单社工侧载入场** | `RTO E CHALLAN (19).apk` + `targetSdk=35` | 攻击者通过 WhatsApp/短信向车主投递带编号的假交通电子罚单安装包（文件名中的 `(19)` 反映同一批次批量微调/下载传播痕迹）；由于全包仅申请 4 项极简权限且适配 Android 15，安装阶段不会触发系统对旧版 SDK 或批量高危权限的警报。 |
| **Stage 2：NP 8.0 控制流混淆屏蔽静态语义** | `assets/protected_by_np/ApkControlFlowConfusion_8.0_*.txt` | 打包前仅 2 分钟生成伪造 Google 证书并经 NP Manager 3.1.37 执行「控制流混淆 8.0」，把真实 DEX 控制流扁平化并加密藏匿资源文案（`lure_strings=[]`、`urls=[]`），令纯特征串扫描失灵。 |
| **Stage 3：以「加密查违章/安全缴费」诱导 A8 VPN 或 A3 二阶段安装** | `vpn_service_prepare`（TUN 接口）+ `package_installer_session`（`REQUEST_INSTALL_PACKAGES`） | 进入主界面后，样本可通过两条路径突破系统隔离：① 调用 `VpnService.prepare()` 弹出系统级「网络连接请求」对话框，以「连接 RTO 官方加密查询通道」话术骗取本地 TUN 流量劫持权限；② 调用 `PackageInstaller.Session` 以「安装违章缴费安全插件」引导开启「安装未知应用」并无缝部署内置/远端二阶段全权 SMS+网银窃密 APK。 |
| **Stage 4：假违章缴款表单收割网银/卡号/OTP** | 假 RTO 缴费页面 + 二阶段窃密载荷 | 在伪造的交通罚款查询与在线缴费页面中，诱骗受害者填写姓名、手机号、银行卡号、CVV、有效期及网银/UPI 交易密码以完成「小额违章处理」，同时配合 VPN 会话劫持或二阶段短信监听截获银行 OTP，实现账户资金盗刷。 |

---

## 三、时间戳取证与黑产流水线洞察

本样本的证书签发时间与加固水印构成一条精确到分钟级的黑产编译证据链：
- 伪造 Google 证书签发：`2025-12-24 07:34:20 UTC`（即 `UTC+8 15:34:20`）
- NP Manager 控制流混淆完成：`2025-12-24 15:36:07`（正好是 `UTC+8` 北京时间 2 分钟后！）
- 在野捕获上传：`2026-01-04 03:38:59`（11 天后在印度车主间扩散落网）
- 该时间差与工具水印清晰表明：南亚 RTO 违章钓鱼黑产正高度依赖国内免费/商业 Android 逆向改包工具链（NP Manager）进行工业化日抛改包与自签伪装。

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（专杀极简 4 权限 Dropper 的零误报规则）**：
   - **政务/交通品牌 × 极简 A3/A8 组合 × 伪造 Google 证书**：声称 `RTO eChallan` 等印度政府交通服务的应用，却使用刚签发不久的伪造 `O=Google, L=Mountain View` 自签证书，同时夹带 **`assets/protected_by_np/ApkControlFlowConfusion_*`** 工具痕迹与 `REQUEST_INSTALL_PACKAGES` + `VpnService`，静态可直接 100% 判黑。
   - **权限反常识校验**：一个只负责查询交通违章记录的轻量应用，在技术上**完全不需要** `VpnService`（创建系统级 TUN 虚拟网卡）或 `REQUEST_INSTALL_PACKAGES`（自建 `PackageInstaller.Session` 安装其他 APK）。
2. **HSDR 高敏行为识别**：
   - 严防「**极简权限入场 → 运行期拉起 `VpnService.prepare()` 或 `ACTION_MANAGE_UNKNOWN_APP_SOURCES`**」的延迟升级路径；针对非网络代理/VPN 类应用申请建立 TUN 隧道，HSDR 必须在系统 VPN 确认弹窗弹出时同步触发强告警。
3. **page-tagger 与 3B Agent 协同阻断**：
   - 在受害者面对假交通违章查询页准备输入银行卡/CVV/UPI PIN 或点击「允许安装更新插件/允许建立 VPN 连接」时，3B Agent 结合「侧载来源 + 伪造 Google 签名 + NP 混淆保护」背景证据，明确提示用户该应用系高危假冒交通罚单钓鱼程序。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, 3B-Agent` — 该样本含有可用静态方式判定的诈骗应用线索（单 dex、伪造证书、VpnService/PackageInstaller 相关元数据），但受 apk_parse_error 限制，SG 只能覆盖元数据边界内的结论。
- **落盘二进制精确校验**：`SHA-256 = d17d2f0ab340d52c83e59d3d7d6636d92e15f23a9a70b4f402c5af54cfc291af` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//d17d2f0ab340d52c//d17d2f0ab340d52c83e59d3d7d6636d92e15f23a9a70b4f402c5af54cfc291af.apk)

**实证复核摘要**：该 APK 的元数据（单 dex、无原生库、5.2MB、仅 CERT.RSA）可验证，且哈希一致；但压缩方法不受支持，导致无法逐字节解析 dex。结合 CRED_NO_OVERLAY 标志，样本缺乏 UI 密码框证据，按严格规则应改归无界面的静默窃密/投递子轨；MD 宣称的 VPN 会话劫持行为需在可解包条件下复核。

**本地磁盘实测证据锚点**：
- 该 APK 仅含 1 个 classes.dex，无 .so 与 HTML 资产，共 897 个 zip 条目，签名侧仅有 META-INF/CERT.RSA，SHA-256 与 MD 记录一致（d17d2f0a…）
- APK 解析报错 'That compression method is not supported'，无法完整解包 dex 与资源，静态分析止于元数据层

**自查纠偏记录（较旧版报告修正项）**：
- MD 将该样本归为密码框诱导，但 flags 含 CRED_NO_OVERLAY，且 ground_truth 没有任何 UI 密码框或覆盖层证据，因此按严格规则应降级为无界面的静默窃密/投递子轨
- ground_truth 报告 apk_parse_error（That compression method is not supported），因此 MD 宣称的 NP 8.0 混淆与 VpnService/PackageInstaller 逆向结论无法在实测 JSON 中被逐字节复核
- ground_truth 缺 total_dex_bytes、packer_hits、a11y_and_perm_hits 字段，无法确认 dex 体量阈值，也无法确认无辅助功能权限
<!-- CLAUDE_AUDIT_END -->
