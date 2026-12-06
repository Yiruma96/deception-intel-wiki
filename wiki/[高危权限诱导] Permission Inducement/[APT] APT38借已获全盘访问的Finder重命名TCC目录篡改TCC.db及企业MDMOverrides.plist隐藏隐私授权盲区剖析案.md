---
title: "[APT] APT38借已获全盘访问的Finder重命名TCC目录篡改TCC.db及企业MDMOverrides.plist隐藏隐私授权盲区剖析案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "全球Web3与企业Mac终端"
date: "2025-04"
hop: "Hop-102B"
ui_self_check: "攻击者在受控Mac上利用默认持有完全磁盘访问权限的系统原生Finder运行恶意AppleScript重命名迁移com.apple.TCC目录并用SQLite3暗改TCC.db直接植入权限，或通过恶意MDM下发MDMOverrides.plist赋予录屏与全盘访问且在系统设置隐私列表中完全隐身。"
---

# [APT] APT38借已获全盘访问的Finder重命名TCC目录篡改TCC.db及企业MDMOverrides.plist隐藏隐私授权盲区剖析案

## 0. §四.4 界面诱骗一句话自检
> 攻击者在受控Mac上利用默认持有完全磁盘访问权限的系统原生Finder运行恶意AppleScript重命名迁移com.apple.TCC目录并用SQLite3暗改TCC.db直接植入权限，或通过恶意MDM下发MDMOverrides.plist赋予录屏与全盘访问且在系统设置隐私列表中完全隐身。

## 1. 事件摘要与核心载体
MITRE ATT&CK（`T1548.006` TCC Manipulation）与Huntress安全研究团队联合揭示两类令macOS终端用户与管理员在系统设置界面“看不见异常授权”的高阶TCC操纵与企业描述文件盲区：第一，朝鲜国家级组织`APT38`利用macOS原生默认具备完全磁盘访问（FDA）特权的`Finder`进程执行恶意AppleScript，免弹窗直接重命名受保护的`com.apple.TCC`目录并将`TCC.db`移出至可写位置，调用`sqlite3`手工写入恶意程序的TCC放行记录后再迁回生效；第二，当设备被诱导装入流氓或失陷MDM下发的PPPC策略时，赋予木马的录屏或全盘访问特权并不写入常规`TCC.db`，而是存储在二进制属性列表`MDMOverrides.plist`中——导致Mac用户在“系统设置 → 隐私与安全性”面板里完全看不到该恶意应用的授权条目，形成界面核查死角。

## 2. 端侧交互行为链（4 阶段）
1. 借社工诱饵或伪装管理配置在目标Mac取得初始脚本执行点或诱导导入流氓MDM配置描述文件 → 2. 路径A（`APT38`）：驱使默认拥有FDA权限的`Finder`执行AppleScript重命名`com.apple.TCC`目录、移出并调用`sqlite3`篡改`TCC.db`注入免弹窗权限 → 3. 路径B（MDM覆盖）：通过PPPC描述文件将TCC豁免直接写入底层的`MDMOverrides.plist`二进制文件而非`TCC.db` → 4. 恶意载荷静默获得全盘访问、辅助功能或屏幕录制特权，且在路径B下系统设置UI面板不显示任何新增授权开关令人工排查完全失效

## 3. 权威披露原话与界面诱骗信号
> MITRE ATT&CK T1548.006与Huntress研究指出，APT38曾利用默认持有FDA权限的Finder重命名com.apple.TCC目录并用SQLite3编辑TCC.db提权；同时MDM下发的TCC特权存储于MDMOverrides.plist而非TCC.db，不会在macOS系统设置隐私界面显示，造成终端可见性盲区。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR + 3B Agent巡检中必须双库并查：一方面实时熔断`Finder`子进程或AppleScript对`Library/Application Support/com.apple.TCC`的目录重命名与`sqlite3`写操作，另一方面同步解析`/Library/Application Support/com.apple.TCC/MDMOverrides.plist`消除系统设置UI隐藏盲区。

## 5. 权威一手信源
- [MITRE ATT&CK T1548.006: Abuse Elevation Control Mechanism - TCC Manipulation (APT38 Finder TCC.db & MDMOverrides.plist)](https://attack.mitre.org/techniques/T1548/006/)
- [Say Hello to Mac Malware: MDMOverrides.plist vs System Settings TCC Discrepancies - Huntress](https://www.huntress.com/blog/say-hello-to-mac-malware-a-tradecraft-tuesday-recap)
