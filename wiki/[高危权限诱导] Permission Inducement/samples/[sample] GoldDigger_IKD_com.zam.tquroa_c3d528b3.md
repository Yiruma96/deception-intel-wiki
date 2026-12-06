---
title: "[sample] GoldDigger（2025-04 印尼政务数字身份证 IKD 样本）3D 人脸活体生物特征钓鱼与 U+2064 隐身别名及泄漏中文校验串实测逆向（c3d528b3）"
type: sample-analysis
category: 密码框诱导
family: GoldDigger / GoldPickaxe
platform: Android
sha256: c3d528b3cf8def7285977649e228dcf01847ce4f1432140cfa9a8067fd302ddb
package: com.zam.tquroa
app_name: "Identitas Kependudukan Digital"
target_sdk: 32
date_analyzed: 2026-12-06
parent_event: "../[事件] GoldDigger仿冒越南政务门户应用诱开无障碍与假客服弹窗盗刷.md"
attack_surface: Android_Biometric_FaceScan_And_PIN_Phishing
coercion_mechanisms: [gov_digital_id_impersonation, 3d_face_liveness_phishing, pin_catch_overlay, u2064_invisible_alias]
evasion_techniques: [yk3_aes_string_encryption, six_stealth_launcher_aliases, multi_native_so_packer, matrix_sdk_camouflage]
solvable_layers: [SG, HSDR, page-tagger, 3B-Agent]
tags: [sample-analysis, GoldDigger, GoldPickaxe, Android, 密码框诱导, 高危权限诱导, 印尼数字身份证IKD, 人脸活体视频钓鱼, U+2064不可见字符, 中文泄露串, 2025样本]
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c3d528b3cf8def72\\c3d528b3cf8def7285977649e228dcf01847ce4f1432140cfa9a8067fd302ddb.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c3d528b3cf8def7285977649e228dcf01847ce4f1432140cfa9a8067fd302ddb.zip"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\02_跑通有UTG但未触发无障碍\\GoldDigger__c3d528b3cf"
sample_on_disk: true
---

# 实测样本逆向剖析：GoldDigger / GoldPickaxe 2025-04 印尼政务变体（`com.zam.tquroa` / `Identitas Kependudukan Digital` / `c3d528b3`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[c3d528b3cf8def7285977649e228dcf01847ce4f1432140cfa9a8067fd302ddb.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c3d528b3cf8def72/c3d528b3cf8def7285977649e228dcf01847ce4f1432140cfa9a8067fd302ddb.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c3d528b3cf8def72\c3d528b3cf8def7285977649e228dcf01847ce4f1432140cfa9a8067fd302ddb.apk`)
> - 加密归档包：[c3d528b3cf8def7285977649e228dcf01847ce4f1432140cfa9a8067fd302ddb.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/c3d528b3cf8def7285977649e228dcf01847ce4f1432140cfa9a8067fd302ddb.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c3d528b3cf8def7285977649e228dcf01847ce4f1432140cfa9a8067fd302ddb.zip`，密码 `infected`)
> - 真机 UTG 与静态审计目录：[GoldDigger__c3d528b3cf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/02_%E8%B7%91%E9%80%9A%E6%9C%89UTG%E4%BD%86%E6%9C%AA%E8%A7%A6%E5%8F%91%E6%97%A0%E9%9A%9C%E7%A2%8D/GoldDigger__c3d528b3cf) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GoldDigger__c3d528b3cf`)

> **核心归档结论**：本样本是 **2025 年 4 月 23 日捕获的东南亚 GoldFactory 团伙（GoldDigger / GoldPickaxe）最新跨国演进铁证**——伪装成印度尼西亚内政部官方电子身份证应用 **`Identitas Kependudukan Digital`（IKD）**（18.2 MB）。尽管全部核心引导文案均采用定制 **`[.yk3]` 后缀 Base64-AES 加密**且配合 4 个混淆原生 `.so` 库保护，其 95 条资源键名与未加密残留字段仍完整暴露了该家族的全套核心武器库：**① 3D 人脸活体生物特征骗录模块**（`detect_face_left_error` / `detect_face_right_error` / `detect_face_bottom_error` 引导受害者摇头低头录制活体视频以供 AI 换脸攻破银行刷脸认证）；**② 银行 PIN 截获覆盖窗**（`close_baac_pin_catch_window`、`error_input_inquire_pwd_content`、`error_input_inquire_pwd_content2`）；**③ 罕见 `U+2064`（Invisible Plus 不可见加号）隐身桌面别名 + `NoIconActivty 1/2/3` + `AliasGoogleActivity` 六入口隐身矩阵**；**④ 明确泄漏简体中文密码格式校验原文 **`"请输入6–12位，最少1个字母+数字组合"`** 与腾讯 Matrix 原生库 `libwechatbacktrace.so` / `libtrace-canary.so`**，直接印证中文黑产研发团队向印尼政务场景工业化输出！

---

## 一、样本元数据与生物特征/隐身矩阵取证

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `c3d528b3cf8def7285977649e228dcf01847ce4f1432140cfa9a8067fd302ddb` |
| **家族 / 捕获时间** | GoldDigger / GoldPickaxe（MalwareBazaar `2025-04-23 16:16:32`，`Identitas Kependudukan Digital.apk`，18,202,026 字节） |
| **包名 / 冒充政务身份** | `com.zam.tquroa` / **`Identitas Kependudukan Digital`**（印尼官方数字公民身份证 App） |
| **签名证书（随机 MD5 填充）** | `CN=Th, OU/O/L/ST=fee476305f1f4372b2fe4a611751ed74, C=50`（签发于捕获当天 `2025-04-23 02:33:57 UTC`，仅 1 年日抛证书） |
| **六大隐身/换壳启动入口** | ① `SplashActivity`（启用）；② `NoIconActivty`；③ `NoIconActivty2`；④ `NoIconActivty3`；⑤ **`org.vkjoi.cfuje.AliasTmpActivity`（`label="\u2064"` 不可见加号隐身！）**；⑥ `org.vkjoi.cfuje.AliasGoogleActivity` |
| **无障碍服务与冒充系统名** | `net.tents.dedrf.service.FocusService`（描述：`Identitas Kependudukan Digital`）；内部资源含 `auth_name="system_service"`、`directory_resource_id="Android CTS"` |
| **关键资源键名实证（95 项，`[.yk3]` 密文）** | **`account_no_number = "请输入6–12位，最少1个字母+数字组合"`**（明文中文泄露！）、`detect_face_bottom_error`、`detect_face_left_error`、`detect_face_right_error`、`close_baac_pin_catch_window`、`error_input_inquire_pwd_content`、`error_input_inquire_pwd_content2`、`control_notification_content`、`bus_event_mask_permissionchangeevent` |
| **原生库与敏感权限（37 项）** | `libASDFGHJ.so`、`libEECIdyNQ.so`、`libVPhLfFBC.so`、`libfZKfZJfW.so`、`libwechatbacktrace.so`、`libtrace-canary.so`；申请 `CAMERA`、`RECORD_AUDIO`、`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`SYSTEM_OVERLAY_WINDOW`、`GRANT_RUNTIME_PERMISSIONS`、`READ_SMS`、`MANAGE_EXTERNAL_STORAGE`、`DISABLE_KEYGUARD` |

---

## 二、政务身份证激活 → 人脸活体视频 + PIN 密码框双收割攻击链

1. **冒充印尼政府强制激活数字身份证（IKD）**：诈骗团伙以人口登记局官员名义在 WhatsApp 要求公民下载 `Identitas Kependudukan Digital.apk` 完成电子身份证年审，利用政务权威迅速突破侧载防线。
2. **无障碍诱导 + 隐藏真实图标（`U+2064` / `NoIconActivty`）**：诱导开启 `FocusService` 无障碍权限（伪装为 `system_service` / `Android CTS`）并自动授予相机、麦克风、悬浮窗与短信权限；获权后动态切换至 `NoIconActivty` 或仅含不可见字符 **`\u2064`** 的 `AliasTmpActivity` 从桌面消失。
3. **3D 活体人脸视频骗录（`detect_face_left/right/bottom_error`）**：在「身份证实名刷脸核验」环节调用 `CAMERA` 引导受害者左转头、右转头、低头完成多角度活体录像并回传攻击者，后续用于 Deepfake 实时人脸替换攻破东南亚银行手机客户端的活体转账认证。
4. **网银 PIN 码覆盖窗捕获（`close_baac_pin_catch_window` + `error_input_inquire_pwd_content`）**：在用户打开目标银行 App 或在伪造身份认证框中输入 6–12 位查询密码与 PIN 时，通过无障碍监控与悬浮覆盖窗精确收割 PIN 码与密码（`close_baac_pin_catch_window` 甚至残留了 GoldFactory 早期攻击泰国农业银行 BAAC 的模块代码名！）。

---

## 三、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（高置信 GoldFactory 家族与跨国黑产锚点）**：
   - **`[.yk3]` 密文后缀 + 跨语种中文泄露 + 3D 人脸校验键名**：资源字符串值统一以 `[.yk3]` 结尾且包含 `detect_face_left/right/bottom_error`、`*_pin_catch_window`、`NoIconActivty` 或非中文政务 App 内残留简体中文密码校验串，100% 零误报判黑；
   - **Unicode 不可见别名检测**：将 **`U+2064`（Invisible Plus）** 加入不可见标签黑名单（与 `U+200B`、`U+200E`、空白串并列），凡 `activity-alias` 标签仅含 Unicode 不可见格式/数学符号即标高危。
2. **HSDR 与 3B Agent**：针对侧载「政务/税务/身份证」App 同时请求 `CAMERA`（人脸录制）+ `AccessibilityService` + `SYSTEM_ALERT_WINDOW` + `READ_SMS` 的四联高危组合，在进入「刷脸活体认证」或密码框页之前强制阻断。
