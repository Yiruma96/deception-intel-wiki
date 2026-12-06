---
title: "[sample] Vultur 官方商店一阶段投递器 Piccolo Filemanager 篡改开源 Amaze 并借 webnotes.pro 死信箱投递二阶段实测逆向（bca6f9f2）"
type: sample-analysis
category: 高危权限诱导
family: Vultur
platform: Android
sha256: bca6f9f22b2045e8218f07dd76ce2759fa21e542c2e76e3733fed99153207d39
package: com.piccolo.filemanager
app_name: "Piccolo Filemanager"
target_sdk: 31
date_analyzed: 2026-12-06
parent_event: "../[事件] Vultur 伪装McAfee Security与短信电话混合社工VNC控屏木马.md"
attack_surface: Android_Stage1_PlayStore_Dropper
coercion_mechanisms: [open_source_trojanized_utility, saf_storage_lure, fake_plugin_update_sideload]
evasion_techniques: [zero_accessibility_manifest, dead_drop_webnotes_c2, fake_google_inc_cert, dynamic_dex_loader]
solvable_layers: [SG, HSDR, page-tagger, 3B-Agent]
tags: [sample-analysis, Vultur, Android, A3未知来源安装, 一阶段Dropper, 篡改开源Amaze, 死信箱C2, 零无障碍清单, 伪造Google证书, GooglePlay过审]
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\bca6f9f22b2045e8\\bca6f9f22b2045e8218f07dd76ce2759fa21e542c2e76e3733fed99153207d39.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\bca6f9f22b2045e8218f07dd76ce2759fa21e542c2e76e3733fed99153207d39.zip"
sample_on_disk: true
---

# 实测样本逆向剖析：Vultur 一阶段商店投递器（`com.piccolo.filemanager` / `Piccolo Filemanager` / `bca6f9f2`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[bca6f9f22b2045e8218f07dd76ce2759fa21e542c2e76e3733fed99153207d39.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/bca6f9f22b2045e8/bca6f9f22b2045e8218f07dd76ce2759fa21e542c2e76e3733fed99153207d39.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bca6f9f22b2045e8\bca6f9f22b2045e8218f07dd76ce2759fa21e542c2e76e3733fed99153207d39.apk`)
> - 加密归档包：[bca6f9f22b2045e8218f07dd76ce2759fa21e542c2e76e3733fed99153207d39.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/bca6f9f22b2045e8218f07dd76ce2759fa21e542c2e76e3733fed99153207d39.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\bca6f9f22b2045e8218f07dd76ce2759fa21e542c2e76e3733fed99153207d39.zip`，密码 `infected`)

> **核心归档结论**：本样本（`com.piccolo.filemanager`，6.13 MB，`targetSdk=31`）是 ThreatFabric 曝光的 **Vultur 银行远控木马经典官方商店一阶段 Dropper 真身**。它完美演示了为何大量高危银行木马能够成功上架 Google Play 并在 Android 13+ 上绕过「受限设置」：**① 直接拿知名 GPL 开源项目 `Amaze File Manager` 编译换皮成 `Piccolo Filemanager`**（保留 913 条完整合法文件管理资源与开源版权声明以骗过商店审核）；**② Manifest 刻意零 `AccessibilityService`、零 `DeviceAdmin`、零短信权限**，仅声明文件管理器看似合理的 `MANAGE_EXTERNAL_STORAGE` + `REQUEST_INSTALL_PACKAGES` + `QUERY_ALL_PACKAGES`；**③ 在 `urls` 中埋入极隐蔽的死信箱（Dead-Drop Resolver）配置端点 `hxxps://webnotes[.]pro/piccolomanager/raw`**，待装机潜伏并确认目标后，经 `dynamic_dex_loader` 与 `REQUEST_INSTALL_PACKAGES` 诱导用户以「安装必需扩展/更新组件」为由放行二阶段 Vultur 全权无障碍录屏木马！

---

## 一、样本元数据与开源换皮+死信箱核验

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `bca6f9f22b2045e8218f07dd76ce2759fa21e542c2e76e3733fed99153207d39` |
| **家族 / 捕获时间** | Vultur Stage-1 Dropper（MalwareBazaar `2023-03-13`，6,131,098 字节） |
| **包名 / 显示名** | `com.piccolo.filemanager` / `Piccolo Filemanager`（源码系完整换皮 `github.com/TeamAmaze/AmazeFileManager`） |
| **签名证书（伪造 Google Inc.）** | `CN=Android, OU=Android, O=Google Inc., L=Mountain View, ST=California, C=US`（SHA-256: `86:75:55:68...`，2022-12-23 自签伪造） |
| **特权服务（一阶段零暴露）** | `AccessibilityService = 0`、`DeviceAdmin = 0`、`NotificationListener = 0` |
| **关键投递权限（14 项）** | **`REQUEST_INSTALL_PACKAGES`**、**`MANAGE_EXTERNAL_STORAGE`**、**`QUERY_ALL_PACKAGES`**、`REQUEST_DELETE_PACKAGES`、`RECEIVE_BOOT_COMPLETED`、`USE_FINGERPRINT` |
| **死信箱 C2 端点（已去活）** | **`hxxps://webnotes[.]pro/piccolomanager/raw`**（混杂在 19 条合法 GitHub/Apache/XDA 开源 URL 中极难肉眼察觉！） |
| **DEX 隐藏高敏行为（4 项）** | **`dynamic_dex_loader`**、**`device_admin_reset_pwd`**、**`keyguard_pin_check`**、**`a11y_find_by_text`**（以及日志 `"Checking plugin Configurations :"`, `"File configured, will try loading"`） |

---

## 二、开源换皮过审 → 死信箱唤醒 → A3 未知来源安装二阶段投递链

1. **完整真实文件管理功能过审潜伏**：提供原版 Amaze File Manager 全部目录浏览、压缩包解密、FTP 与 SAF 目录授权体验（`Grant SAF access`），确保商店自动化沙箱与用户首日使用零异常。
2. **死信箱配置拉取与云端开关**：后台静默访问公开在线记事本服务 `webnotes[.]pro/piccolomanager/raw` 获取二阶段 Vultur 载荷下载地址与启用开关（`Checking plugin Configurations :` → `File configured, will try loading`），随时可切换 C2 而无需重新发版。
3. **A3 安装未知应用诱导二阶段落地**：通过弹窗借口「下载云插件/更新关键文件组件」（复用/模仿合法提示 `"Piccolo Filemanager Cloud plugin not found"` 语境），利用 `REQUEST_INSTALL_PACKAGES` 诱使受害者放行未知来源安装，从而将真正的 Vultur 无障碍 VNC + 键盘记录载荷无缝植入设备。

---

## 三、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（专杀「开源换皮 + 死信箱 Dropper」高置信规则）**：
   - 开源文件管理器换皮（`com.amaze.cloud.permission` 残留但非官方包名）+ 伪造 `O=Google Inc.` 自签证书 + **`REQUEST_INSTALL_PACKAGES`** + DEX 内嵌 `dynamic_dex_loader` + `device_admin_reset_pwd` + 公开粘贴板/记事本死信箱域名（`webnotes.pro` / `pastebin` / `telegra.ph`），静态可直接识破其 Dropper 本质。
2. **HSDR 高敏行为识别（聚焦 A3 安装前夕拦截）**：
   - 与 Mandrake `AirFS`（`31fdbea5`）同属「**零无障碍清单过审 Dropper**」类别：防线不能只押注在无障碍阶段，必须在非商店工具类 App 发起 **`REQUEST_INSTALL_PACKAGES` / `ACTION_MANAGE_UNKNOWN_APP_SOURCES`** 侧载子 APK 的 A3 咽喉环节直接触发 HSDR + 3B Agent 强审拦截！
