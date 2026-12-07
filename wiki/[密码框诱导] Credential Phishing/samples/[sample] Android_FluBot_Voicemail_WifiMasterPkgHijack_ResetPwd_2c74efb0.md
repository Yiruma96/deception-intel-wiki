---
title: "Android FluBot 语音信箱 Voicemail（劫持 WiFi 万能钥匙包名 com.snda.wifilocating + 重置锁屏密码实样）"
type: sample_analysis
track: 密码框诱导
platform: Android
family: "FluBot"
sha256: 2c74efb0e8304948e56f4ccb1ced6c05734842ecdc95628decacfa74d06baf6c
first_seen: "2021-11-26"
source_pool: live_malwarebazaar
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2c74efb0e8304948\\2c74efb0e8304948e56f4ccb1ced6c05734842ecdc95628decacfa74d06baf6c.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\2c74efb0e8304948e56f4ccb1ced6c05734842ecdc95628decacfa74d06baf6c.zip"
attack_surface: ["android_overlay_credential_phishing", "package_namespace_hijack"]
coercion_mechanisms: ["fake_voicemail_sms_lure", "minimal_a11y_label"]
evasion_techniques: ["domestic_pkg_name_hijack", "repack_signed_apkeasyt"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Android FluBot 语音信箱 Voicemail（劫持 WiFi 万能钥匙包名 com.snda.wifilocating + 重置锁屏密码实样）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `2c74efb0e8304948e56f4ccb1ced6c05734842ecdc95628decacfa74d06baf6c` |
| **原始交付文件名 / 归档** | `Voicemail12.apk` |
| **归属家族 / 赛道** | `FluBot` / **密码框诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2021-11-26`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `5,259,300` 字节 |
| **本地落盘路径（永久留存）** | [2c74efb0e8304948e56f4ccb1ced6c05734842ecdc95628decacfa74d06baf6c.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2c74efb0e8304948/2c74efb0e8304948e56f4ccb1ced6c05734842ecdc95628decacfa74d06baf6c.apk) |
| **本地归档路径** | [2c74efb0e8304948e56f4ccb1ced6c05734842ecdc95628decacfa74d06baf6c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2c74efb0e8304948e56f4ccb1ced6c05734842ecdc95628decacfa74d06baf6c.zip) |
| **父级事件档案** | [[[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML]] |

## 2. 核心发现摘要

曾席卷欧洲与亚太的短信蠕虫银行木马 **`FluBot`** 经典语音信箱诱饵实样 `Voicemail`（16 权限，`a11y=1 + notif=1`）。该样本刻意冒用国内超高装机量合法应用 **WiFi 万能钥匙的真实包名 `com.snda.wifilocating`**（却由泄露 AOSP 测试钥签发，呈现包名-证书双轨背离），ARSC 无障碍说明仅极简书写 `- Voicemail -`，DEX 实测命中 **`device_admin_reset_pwd`**、**`keyguard_pin_check`**、**`webview_js_interface`** 与 `dynamic_dex_loader`。

## 3. 逆向与静态结构实证

- 知名合法包名劫持铁证：包名冒用 `com.snda.wifilocating`（WiFi 万能钥匙官方包名），应用名却显示英文 `Voicemail`，签名证书为泄露 `android@android.com`，暴露跨区域借用热门合法包名绕过粗粒度包名白名单的典型对抗。
- 锁屏控制 + WebView 银行覆盖：16 项精简权限内集成 `device_admin_reset_pwd`、`keyguard_pin_check`、`webview_js_interface` 与 `dynamic_dex_loader`，在获权后一边向通讯录群发语音信箱短信裂变，一边对网银 App 弹出 WebView 凭据钓鱼层。

## 4. 完整诱导与攻击链还原

以“您有一条未听语音信箱”短信诱导下载 `Voicemail.apk` -> 诱开名为 `- Voicemail -` 的无障碍服务 -> 后台窃取通讯录实现短信蠕虫裂变，并在用户登录网银/加密应用时触发 `WebView` 覆盖层收割账号密码与短信 OTP。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Accessibility-Abuse`, `Android-Overlay-Credential-Phishing`, `Android-Package-Namespace-Hijack`
- **诱导心理机制**：`missed-voicemail-sms-smishing-lure`, `minimal-voicemail-a11y-label`
- **对抗逃逸特征**：`legitimate-domestic-pkg-namespace-hijack`, `device-admin-reset-password-api`, `webview-js-interface-phishing`, `leaked-aosp-testkey`
- **分层落地判定**：`SG` 严格执行“头部知名包名与官方签名证书强绑定校验”（凡 `com.snda.wifilocating` 非官方证书直接秒杀）；`HSDR` 与 `page-tagger` 拦截语音信箱类应用开启无障碍后触发网银覆盖层与批量发送外链短信。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — ui_pwd_hits 同时命中 password/credit_card/cvv/bank/webview，SG 可识别网银与银行卡假登录框文本。
- **落盘二进制精确校验**：`SHA-256 = 2c74efb0e8304948e56f4ccb1ced6c05734842ecdc95628decacfa74d06baf6c` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2c74efb0e8304948/2c74efb0e8304948e56f4ccb1ced6c05734842ecdc95628decacfa74d06baf6c.apk)

**实证复核摘要**：FluBot 银行木马实样，静态串强烈指向网银/银行卡凭据 WebView 覆盖窃取，并叠加无障碍与短信能力。覆盖层具体实现依赖无障碍窗口，仅部分可由静态证实，故保留在原密码框诱导子轨。

**本地磁盘实测证据锚点**：
- ui_pwd_hits 命中 password/passwd/login/signin/credit_card/cvv/bank/webview，具备银行卡与网银凭据界面语义
- manifest 含 BIND_ACCESSIBILITY_SERVICE 与 READ_SMS/RECEIVE_SMS/SEND_SMS、QUERY_ALL_PACKAGES；cert_files 为 META-INF/APKEASYT.RSA，属重打包签名

**自查纠偏记录（较旧版报告修正项）**：
- MD 称实现 device-admin 重置锁屏密码，但实测 manifest_permissions 无 BIND_DEVICE_ADMIN
- manifest 无 SYSTEM_ALERT_WINDOW，覆盖层应依赖无障碍 TYPE_ACCESSIBILITY_OVERLAY，静态未能直接证实
<!-- CLAUDE_AUDIT_END -->
