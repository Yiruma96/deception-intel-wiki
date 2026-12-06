---
title: "Android Alien 仿 Android-UPDATE（18 权限内集齐 10/10 满配 DEX 原语：USSD 呼叫转移+默认短信+锁屏实样）"
type: sample_analysis
track: "高危权限诱导"
platform: "Android"
family: "Alien"
sha256: "92961b73092ec2355b133a3de81ce40245f391b229e5699b263fb596184c7ad4"
first_seen: "2021-12-07"
source_pool: "live_malwarebazaar"
parent_event: "[事件] Alien安卓银行木马伪装邮政与疫情工具诱导无障碍联动开启通知监听窃取双因素动态码案.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\92961b73092ec235\92961b73092ec2355b133a3de81ce40245f391b229e5699b263fb596184c7ad4.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\92961b73092ec2355b133a3de81ce40245f391b229e5699b263fb596184c7ad4.zip"
attack_surface: ["Android-Accessibility-Abuse", "Android-USSD-CallForwarding", "Android-DefaultSMS-Hijack", "Android-DeviceAdmin-Lock"]
coercion_mechanisms: ["fake-android-system-update-lure"]
evasion_techniques: ["compact-18-permission-full-arsenal", "leaked-aosp-testkey", "dynamic-dex-loader", "notif-listener-settings-jump"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# Android Alien 仿 Android-UPDATE（18 权限内集齐 10/10 满配 DEX 原语：USSD 呼叫转移+默认短信+锁屏实样）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `92961b73092ec2355b133a3de81ce40245f391b229e5699b263fb596184c7ad4` |
| **原始交付文件名 / 归档** | `vpc0uUb5QX.apk` |
| **归属家族 / 赛道** | `Alien` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2021-12-07`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `361,949` 字节 |
| **本地落盘路径（永久留存）** | [92961b73092ec2355b133a3de81ce40245f391b229e5699b263fb596184c7ad4.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/92961b73092ec235/92961b73092ec2355b133a3de81ce40245f391b229e5699b263fb596184c7ad4.apk) |
| **本地归档路径** | [92961b73092ec2355b133a3de81ce40245f391b229e5699b263fb596184c7ad4.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/92961b73092ec2355b133a3de81ce40245f391b229e5699b263fb596184c7ad4.zip) |
| **父级事件档案** | [[[事件] Alien安卓银行木马伪装邮政与疫情工具诱导无障碍联动开启通知监听窃取双因素动态码案]] |

## 2. 核心发现摘要

`Cerberus` 演进分支 **`Alien`** 仿冒系统升级 `Android-UPDATE` 的全能实样（`pkg=com.mhiauaqmlacl.ypmsfwbkjhsbeoz`，`targetSdk=29`）。尽管仅申请 18 项精简权限，其 DEX 却实测命中 **10/10 满配攻击原语**：无障碍控制（`a11y_find_by_id`、`a11y_global_action`、`a11y_window_content`）、**USSD 呼叫转移（`call_forwarding_ussd`）**、**抢占默认短信（`default_sms_change`）**、**设备管理远程锁屏（`device_admin_lock`）**、通知监听强制跳转（`notif_listener_jump`）、锁屏 PIN 检测、WebView JS 注入与动态 DEX 加载，是端侧全链路能力标定的基准教材样本。

## 3. 逆向与静态结构实证

- 10/10 全满配 DEX 能力矩阵：在 18 项权限的紧凑清单下集齐 USSD 呼叫转移、默认短信接管、通知监听跳转、设备管理锁屏、无障碍自动点选与 WebView 注入，证明**仅靠权限总数阈值极易漏判精简高能木马**。
- 三高危组件全开：`a11y=1 + admin=1 + notif=1`，搭配 `Android-UPDATE` 假系统更新身份降低用户戒备。
- 泄露 AOSP 测试钥 `android@android.com` + 随机 30 字符包名。

## 4. 完整诱导与攻击链还原

以“Android 系统紧急安全更新”诱导侧载 `Android-UPDATE` -> 诱开无障碍后通过自动跳转与代点连续夺取通知监听、默认短信与设备管理员 -> 下发 USSD 呼叫转移截断银行核验来电并借 WebView 注入盗取网银与 2FA。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Accessibility-Abuse`, `Android-USSD-CallForwarding`, `Android-DefaultSMS-Hijack`, `Android-DeviceAdmin-Lock`
- **诱导心理机制**：`fake-android-system-update-lure`
- **对抗逃逸特征**：`compact-18-permission-full-arsenal`, `leaked-aosp-testkey`, `dynamic-dex-loader`, `notif-listener-settings-jump`
- **分层落地判定**：`SG` 直接命中 `a11y + call_forwarding_ussd + default_sms_change + device_admin_lock` 十项原语与假系统更新名；`HSDR` 在运行期逐环节阻断无障碍代点抢占默认短信角色与隐蔽发起 USSD 呼叫转移；`page-tagger` 与 `3B-Agent` 全链封堵。
