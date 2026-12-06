---
title: "[sample] SpyMax (fight.participate.messenger / ee7cc851) 2025-02 南京NP证书+OPPO/OPLUS国产权限与14项全栈劫持API(含抹机与VPN)逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "SpyMax"
platform: "Android"
sha256: "ee7cc851be4cad81c90ea41ee57aab88f9aa07ab2ec36c1c5c22ce771b9e6aae"
package: "fight.participate.messenger"
parent_event: "../[事件] CraxsRAT（SpyMax）东南亚假外卖快递App 5分钟窃密木马.md"
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ee7cc851be4cad81\\ee7cc851be4cad81c90ea41ee57aab88f9aa07ab2ec36c1c5c22ce771b9e6aae.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\ee7cc851be4cad81c90ea41ee57aab88f9aa07ab2ec36c1c5c22ce771b9e6aae.zip"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_accessibility_overlay", "android_device_admin_wipe", "android_vpn_service", "android_media_projection", "android_oem_oppo_oplus"]
coercion_mechanisms: ["fake_photos_file_decoy", "blank_a11y_service_name", "oem_oppo_oplus_bypass_perms"]
evasion_techniques: ["nanjing_np_manager_cert", "14mb_bloated_apk", "dynamic_dex_loader", "virtual_display_hidden_control"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# [sample] SpyMax (`fight.participate.messenger` / `ee7cc851`) 2025-02 南京 NP 证书 + OPPO/OPLUS 国产权限与 14 项全栈劫持 API 逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 首发时间 | **SpyMax / CraxsRAT (2025-02-09)** → [CraxsRAT（SpyMax）假应用 5 分钟窃密木马案](../[事件]%20CraxsRAT（SpyMax）东南亚假外卖快递App%205分钟窃密木马.md) |
| 完整 SHA-256 | `ee7cc851be4cad81c90ea41ee57aab88f9aa07ab2ec36c1c5c22ce771b9e6aae` |
| 包名 / 应用名 / 大小 | `fight.participate.messenger` / `fotos`（西/葡语“照片”社工诱饵）/ `minSdk=21 → targetSdk=29` / `14,074,566` 字节 |
| 签名证书 | **南京 NP 管理器公开签名**：`CN=np, OU=np, O=np, L=南京, ST=江苏, C=中国` |
| 核心组件与国产 OEM 权限 | 匿名无障碍服务 + 匿名 `VpnService` + 设备管理 `..._AR`；显式申请国产厂商权限 **`OPPO_COMPONENT_SAFE`、`OPLUS_COMPONENT_SAFE`** ＋ `SYSTEM_ALERT_WINDOW` / `REQUEST_INSTALL_PACKAGES` |
| DEX 高危能力（**14 项**） | `a11y_dispatch_gesture`, `a11y_find_by_id`, `a11y_find_by_text`, `a11y_global_action`, `a11y_window_content`, **`device_admin_lock`**, **`device_admin_wipe`**, `dynamic_dex_loader`, `keyguard_pin_check`, `mediaprojection_capture`, `type_accessibility_overlay`, `virtual_display`, `vpn_service_prepare`, `webview_js_interface` |
| 本地落盘样本路径 | [ee7cc851be4cad81c90ea41ee57aab88f9aa07ab2ec36c1c5c22ce771b9e6aae.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/ee7cc851be4cad81/ee7cc851be4cad81c90ea41ee57aab88f9aa07ab2ec36c1c5c22ce771b9e6aae.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ee7cc851be4cad81\ee7cc851be4cad81c90ea41ee57aab88f9aa07ab2ec36c1c5c22ce771b9e6aae.apk`) |
| 本地加密归档包 | [ee7cc851be4cad81c90ea41ee57aab88f9aa07ab2ec36c1c5c22ce771b9e6aae.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/ee7cc851be4cad81c90ea41ee57aab88f9aa07ab2ec36c1c5c22ce771b9e6aae.zip)（密码 `infected`） |

## 2. 国产厂商权限适配 + 破坏性抹机与隐藏虚拟屏剖析

与 Wave 6 巴西 `SpyMax Credito` 一脉相承，本 `fotos` 诱饵采用南京 NP 管理器二次加壳重签，除常规 14 项高危远控 API（含锁屏与远程恢复出厂抹机 `device_admin_wipe`、本地 VPN 防火墙阻断安全软件联网、隐藏 `VirtualDisplay` 后台操盘）外，明确声明 OPPO/OnePlus/Realme 私有组件放行权限 `OPPO_COMPONENT_SAFE` 与 `OPLUS_COMPONENT_SAFE`，再次实证在野 RAT 构造器已将国产手机 ROM 权限适配做成标准模板。

## 3. 面向检测体系的分层可解决性与评审边界

- **SG + HSDR + 3B-Agent（可稳检 ✅）**：NP 管理器公共签名 + 照片诱饵名 `fotos` + 14 项全栈劫持/抹机/VPN/录屏 API + 国产 OEM 私有权限声明，静态与行为层均可 100% 检出。
