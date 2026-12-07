---
type: sample-analysis
title: "Android 2021-09 BRATA 巴西运营商免费流量诱饵 Vivo Internet Gratis（仅 8 项极简权限却塞满 8/8 全栈 DEX 控屏/黑屏/虚拟显示能力实样）"
track: "高危权限诱导"
platform: "Android"
family: "BRATA-VivoFreeNet-APK"
sha256: "4c57c5eae5a1bae1a50beed28affdff722c89416886e5eda8088a06771cc29c8"
sample_date: "2021-09-14"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4c57c5eae5a1bae1/4c57c5eae5a1bae1a50beed28affdff722c89416886e5eda8088a06771cc29c8.apk"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/4c57c5eae5a1bae1a50beed28affdff722c89416886e5eda8088a06771cc29c8.zip"
parent_page: "[事件] BRATA银行木马假安全警报诱开无障碍盗刷后强制出厂重置.md"
attack_surface: ["Android-Accessibility-Abuse", "Android-Hidden-VNC-MediaProjection"]
coercion_mechanisms: ["brazilian-vivo-carrier-free-internet-lure"]
evasion_techniques: ["8-permission-minimalist-manifest", "virtual-display-zero-brightness-blackscreen-overlay", "forged-google-inc-selfsigned-cert"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Android 2021-09 BRATA 巴西运营商免费流量诱饵 Vivo Internet Gratis（仅 8 项极简权限却塞满 8/8 全栈 DEX 控屏/黑屏/虚拟显示能力实样）

> 归属主线：`高危权限诱导` | 平台：`Android` | 家族：`BRATA-VivoFreeNet-APK` | 关联事件页：[[[事件] BRATA银行木马假安全警报诱开无障碍盗刷后强制出厂重置]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `4c57c5eae5a1bae1a50beed28affdff722c89416886e5eda8088a06771cc29c8` |
| **归档 SHA-256（MalwareBazaar）** | `4c57c5eae5a1bae1a50beed28affdff722c89416886e5eda8088a06771cc29c8` |
| **原始样本名 / 格式 / 体积** | `brata.apk` / `apk` / `1,108,590` bytes |
| **捕获时间 / 家族标签** | `2021-09-14` / `BRATA-VivoFreeNet-APK` |
| **本地解压样本路径（永久留存）** | [4c57c5eae5a1bae1a50beed28affdff722c89416886e5eda8088a06771cc29c8.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/4c57c5eae5a1bae1/4c57c5eae5a1bae1a50beed28affdff722c89416886e5eda8088a06771cc29c8.apk) |
| **本地原始加密归档（永久留存）** | [4c57c5eae5a1bae1a50beed28affdff722c89416886e5eda8088a06771cc29c8.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/4c57c5eae5a1bae1a50beed28affdff722c89416886e5eda8088a06771cc29c8.zip) |

## 2. 核心逆向发现与攻击手法剖析

巴西至欧洲经典高危金融远控木马 **`BRATA` 冒充巴西最大电信商 Vivo 免费上网福利应用 `Vivo Internet Gratis`**（`com.vivointernetgratis`，1.10 MB）。该样本同样是极简清单+极强后台能力的教科书级例证：清单仅申请 **8 项基础权限** + 1 个无障碍服务 `com.vivointernetgratis.AccService`（伪造 `O=Google Inc.` 证书），但 DEX 中却**完整命中 8/8 项全栈控屏与盗刷高危能力**——`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`keyguard_pin_check`、`mediaprojection_capture`、`screen_brightness_zero`（将屏幕亮度强制压零黑屏掩护操作）、`virtual_display`（建立隐藏虚拟显示屏后台操作银行 App）与 `webview_js_interface`！

### 实测字节级取证证据
- 8 权限 vs 8/8 全栈 DEX 能力铁证：`perms=8`、`a11y=com.vivointernetgratis.AccService`；DEX 命中 `a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`keyguard_pin_check`、`mediaprojection_capture`、`screen_brightness_zero`、`virtual_display`、`webview_js_interface`。

## 3. 端到端诱骗与执行链条

以“巴西 Vivo 免费流量”福利弹窗诱骗侧载 -> 借极简 8 权限降低戒心并诱导授权无障碍服务 -> 自动点击同意 `MediaProjection` 录屏并将屏幕亮度归零 -> 借 `virtual_display` 后台静默完成网银转账。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对“极简清单权限 + 无障碍服务 + DEX 同时具备 `screen_brightness_zero`+`virtual_display`+`mediaprojection_capture`”100% 静态判黑；`HSDR` 阻断无障碍服务自动点击系统录屏授权框并拦截异常虚拟显示创建。
