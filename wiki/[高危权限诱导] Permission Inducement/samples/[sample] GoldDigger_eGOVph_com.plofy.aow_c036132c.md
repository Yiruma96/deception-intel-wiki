---
title: "[sample] GoldDigger (com.plofy.aow / c036132c) 2025-03 冒充菲律宾国家政务eGOVph+[.yvb]加密串与简体中文输入校验串泄露逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "GoldDigger"
platform: "Android"
sha256: "c036132c2dbcc26afe2691532c84fa8e57bf59181d31b9abe7eaad31f73fa74c"
package: "com.plofy.aow"
parent_event: "../[事件] GoldDigger仿冒越南政务门户应用诱开无障碍与假客服弹窗盗刷.md"
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c036132c2dbcc26a\c036132c2dbcc26afe2691532c84fa8e57bf59181d31b9abe7eaad31f73fa74c.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c036132c2dbcc26afe2691532c84fa8e57bf59181d31b9abe7eaad31f73fa74c.zip"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_overlay", "android_biometric_face_liveness", "android_pin_harvesting", "android_oem_installed_apps"]
coercion_mechanisms: ["brand_impersonation_philippines_egovph", "baac_pin_catch_overlay_window", "fake_gov_service_a11y_lure"]
evasion_techniques: ["custom_yvb_aes_string_encryption", "md5_random_cert_subject", "leaked_chinese_dev_strings", "oem_get_installed_apps_perm"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# [sample] GoldDigger (`com.plofy.aow` / `c036132c`) 2025-03 冒充菲律宾国家政务 `eGOVph` + `[.yvb]` 加密串与简体中文校验串泄露逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **GoldDigger / GoldFactory (2025-03-25)** → [GoldDigger 仿冒东南亚政务应用诱开无障碍盗刷案](../[事件]%20GoldDigger仿冒越南政务门户应用诱开无障碍与假客服弹窗盗刷.md) |
| 完整 SHA-256 | `c036132c2dbcc26afe2691532c84fa8e57bf59181d31b9abe7eaad31f73fa74c` |
| 包名 / SDK / 大小 | `com.plofy.aow` / `minSdk=26 → targetSdk=32` / `17,140,090` 字节 |
| 桌面名 / 服务类 | **`eGOVph`**（冒充菲律宾国家电子政务门户）｜ 无障碍：`org.ogtyj.ololu.service.FocusService`（`description="eGOVph"`） |
| 签名证书 | 32 位随机 MD5 串自签名：`CN=Th, OU/O/L/ST=f2fc6aba7e40437d8f59a5363d89d00b, C=50` |
| 权限面（33 项） | `BIND_ACCESSIBILITY_SERVICE`, `SYSTEM_ALERT_WINDOW`, `CAMERA`, `RECORD_AUDIO`, `READ_SMS`, `READ_CONTACTS`, `REQUEST_DELETE_PACKAGES`, `QUERY_ALL_PACKAGES` ＋ 国产扩展权限 **`GET_INSTALLED_APPS`** |
| 关键字符串泄露（80 条） | 简体中文遗留 `account_no_number=请输入6–12位，最少1个字母+数字组合` ＋ 泰语银行残留键 `close_baac_pin_catch_window` ＋ 大量 `[.yvb]` 后缀密文串 |
| 本地落盘样本路径 | [c036132c...apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c036132c2dbcc26a/c036132c2dbcc26afe2691532c84fa8e57bf59181d31b9abe7eaad31f73fa74c.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c036132c2dbcc26a\c036132c2dbcc26afe2691532c84fa8e57bf59181d31b9abe7eaad31f73fa74c.apk`) |
| 本地加密归档包 | [c036132c...zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c036132c2dbcc26afe2691532c84fa8e57bf59181d31b9abe7eaad31f73fa74c.zip)（密码 `infected`） |

## 2. 跨东南亚三国政务钓鱼同源团伙铁证（泰国 BAAC → 印尼 IKD → 菲律宾 eGOVph）

1. **与 Wave 6 印尼 IKD 样本 (`c3d528b3`) 的 100% 同源血缘**：本 2025-03 菲律宾 `eGOVph` 样本与 2025-04 印尼 `IKD` 样本一样，完整遗留同一条简体中文密码格式校验提示 **`请输入6–12位，最少1个字母+数字组合`** 以及泰国农业银行窃密窗事件键 **`close_baac_pin_catch_window`** 和权限监听总线事件 **`bus_event_mask_permissionchangeevent`**，仅将每次构建的自定义 AES 字符串混淆后缀由 `[.yk3]` 轮换为 **`[.yvb]`**，确证为同一华语黑产团伙（GoldFactory）在东南亚多国批量复制国家级电子政务 App 实施人脸活体+银行 PIN 收割。
2. **主动适配国产 ROM `GET_INSTALLED_APPS` 权限**：除标准 33 项权限外，显式请求 `GET_INSTALLED_APPS` 以在华为/小米/OPPO/vivo 等国产外销机型上枚举受害者已安装的银行与电子钱包清单。

## 3. 面向检测体系的分层可解决性与评审边界

- **SG + HSDR + page-tagger + 3B-Agent（四层全命中 ✅）**：SG 可直接捕获“非官方签名冒充国家政务门户 `eGOVph` + `FocusService` 无障碍 + `close_baac_pin_catch_window` / `[.yvb]` 特征 + 33 项全量隐私与相机录音权限”；端侧 `page-tagger` + `3B-Agent` 在诱导开启无障碍及假 PIN/人脸采集界面零延迟拦截。
