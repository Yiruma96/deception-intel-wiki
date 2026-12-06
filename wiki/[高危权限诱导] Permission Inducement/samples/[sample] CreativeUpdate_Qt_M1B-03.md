---
title: "[sample] OSX.CreativeUpdate 64MB Qt 自绘框架伪装 Firefox 升级映像与 mdworker 系统进程隐身实测逆向（M1B-03）"
type: sample-analysis
category: 高危权限诱导
family: CreativeUpdate
platform: macOS
sha256: ObjectiveSee_CreativeUpdate_M1B-03
package: org.mozilla.firefox
app_name: "MozillaFirefox / mdworker"
date_analyzed: 2026-12-06
parent_event: "../[事件] OSX.CreativeUpdate劫持知名软件站替换Firefox与OnyX磁盘映像诱导拖入运行掩护后台挖矿案.md"
attack_surface: macOS_SelfDrawn_CrossPlatform_UI
coercion_mechanisms: [trojanized_browser_update, system_process_masquerade, dockless_lsuielement]
evasion_techniques: [qt5_self_drawn_client, spotlight_mdworker_spoofing, firefox_bundle_id_hijack]
solvable_layers: [SG, HSDR, page-tagger, 3B-Agent]
tags: [sample-analysis, CreativeUpdate, macOS, 高危权限诱导, Qt5自绘框架, 冒充mdworker, 盗用Firefox包名, LSUIElement隐身, 原生控件树盲区]
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\CreativeUpdate.zip"
sample_on_disk: true
---

# 实测样本逆向剖析：OSX.CreativeUpdate（`Firefox 58.0.2.dmg` / `mdworker` / `M1B-03`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[CreativeUpdate.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/objective_see/CreativeUpdate.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\CreativeUpdate.zip`)

> **核心归档结论**：本样本（Objective-See 实测档案 `M1B-03`，总包 67.1 MB，68 个成员）是 Patrick Wardle 曝光的 **OSX.CreativeUpdate 供应链/下载站劫持实测真身**。与 Flutter 跨平台自绘样本 `FlutterShell` 互为印证，本样本一方面在 `Firefox 58.0.2.dmg` 中直接盗用官方 `CFBundleIdentifier="org.mozilla.firefox"` 并开启 **`LSUIElement=true`** 隐身驻留；另一方面将核心后门/挖矿客户端封装在名为 **`mdworker`**（冒充 macOS 系统 Spotlight 索引守护进程）的 64 MB **Qt5 跨平台自绘应用**（捆绑无签名 `QtCore.framework` 6.25 MB、`QtNetwork.framework` 1.52 MB、`QtSql.framework`、`QtWebSockets.framework`）内，同时展示了桌面端「系统进程名冒充 + 大体积 Qt 自绘容器造成原生控件树文本盲区」双重对抗手法。

---

## 一、样本元数据与 Qt5 / 系统名冒充取证

| 字段 | 实测值 |
| --- | --- |
| **样本标识 / 来源** | `CreativeUpdate`（Objective-See `blog_0x29` 实测档案 `M1B-03`，`CreativeUpdate.zip`，67,117,622 字节） |
| **假浏览器 DMG 标识** | `CreativeUpdate/Firefox 58.0.2.dmg` → `bundle_name="MozillaFirefox"`、**`bundle_id="org.mozilla.firefox"`**、**`LSUIElement=true`** |
| **Qt5 自绘后门包结构** | `1UQIRIV2MJHGD2F3D2H403W31RTFFF.zip!/mdworker/Frameworks/` 完整打包 `QtCore.framework`（6.25 MB）、`QtNetwork.framework`、`QtSql.framework`、`QtWebSockets.framework` |
| **关键对抗特征** | ① 盗用知名浏览器 `org.mozilla.firefox` 包名却开启 `LSUIElement=true` 隐身；② 可执行目录冒充系统 Spotlight 核心进程 `mdworker`；③ Qt5 自绘框架导致一档纯原生控件树读取受限 |

---

## 二、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（双重零误报身份校验）**：
   - 正常 Mozilla Firefox 绝不会在其主应用 `Info.plist` 中设置 `LSUIElement=true` 隐藏 Dock 图标，也绝不会嵌套一个名为 `mdworker` 且捆绑无签名 Qt5 框架的子目录；「知名浏览器 Bundle ID × 非官方签名 × `LSUIElement=true`」与「非 `/System/Library/` 路径下的第三方 `mdworker` 进程」均为零误报硬规则。
2. **page-tagger 与二档局部 OCR 闭环**：
   - 与 `FlutterShell`（Flutter）、`MacSync`（Electron/WebView）共同构成桌面端跨平台自绘客户端实测矩阵，佐证针对未公证 Qt/Flutter/Electron 模态窗触发按需局部 OCR 的必要性。
