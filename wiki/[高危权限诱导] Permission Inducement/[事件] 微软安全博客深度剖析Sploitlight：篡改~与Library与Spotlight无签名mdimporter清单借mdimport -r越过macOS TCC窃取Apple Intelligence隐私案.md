---
title: "[事件] 微软安全博客深度剖析Sploitlight：篡改~与Library与Spotlight无签名mdimporter清单借mdimport -r越过macOS TCC窃取Apple Intelligence隐私案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-07"
hop: "Hop-113B"
ui_self_check: "攻击者诱骗用户运行普通无特权应用后，无需弹出任何TCC同意框，只需修改无签名.mdimporter插件包内的Info.plist与schema.xml放入~/Library/Spotlight并执行mdimport -r，即可借系统Spotlight索引特权偷读受TCC保护的Apple Intelligence及关联iCloud设备数据。"
---

# [事件] 微软安全博客深度剖析Sploitlight：篡改~与Library与Spotlight无签名mdimporter清单借mdimport -r越过macOS TCC窃取Apple Intelligence隐私案

## 0. §四.4 界面诱骗一句话自检
> 攻击者诱骗用户运行普通无特权应用后，无需弹出任何TCC同意框，只需修改无签名.mdimporter插件包内的Info.plist与schema.xml放入~/Library/Spotlight并执行mdimport -r，即可借系统Spotlight索引特权偷读受TCC保护的Apple Intelligence及关联iCloud设备数据。

## 1. 事件摘要与核心载体
Microsoft Security Blog 发布针对 macOS 重大 TCC 隐私绕过漏洞 **`Sploitlight`**（`CVE-2025-31199`）的完整技术复现与机理剖析。由于系统内置的 Spotlight 索引服务天生持有等同于“完全磁盘访问（Full Disk Access）”的私有权限以索引用户全盘文件，同时允许普通用户在无 Root 权限下向 `~/Library/Spotlight/` 部署自定义且**无需代码签名**的 `.mdimporter` 插件包，攻击者一旦通过社工诱装取得初始用户态执行权，甚至无需重新编译代码，仅需修改插件包内的 **`Info.plist`** 与 **`schema.xml`** 声明目标文件类型，拷贝至 `~/Library/Spotlight` 后调用原生命令 `mdimport -r` 强制重载（并用 `mdimport -L` 验证加载），即可在**完全不触发任何 TCC 隐私弹窗**的前提下，发现并窃取原本受 TCC 严密保护的敏感目录文件，包括由 **Apple Intelligence** 标记的个人行为数据及其他关联同一 iCloud 账号设备的远程缓存信息。

## 2. 端侧交互行为链（4 阶段）
1. **L0 社工诱装普通权限macOS应用或脚本**：受害者运行外观无害的第三方应用，无需授予任何 TCC 权限或输入管理员密码。
2. **L1 篡改无签名.mdimporter清单落户~/Library/Spotlight**：恶意进程动态修改自定义 `.mdimporter` 包的 `Info.plist` 与 `schema.xml` 匹配高敏文件类型，直接写入用户态 `~/Library/Spotlight/`。
3. **L2 调用mdimport -r强制触发系统高权索引服务加载**：通过执行 `mdimport -r` 令具备全盘读取特权的 Spotlight 索引器加载该恶意插件，彻底绕开所有 TCC 同意对话框。
4. **L4 静默提取Apple Intelligence标注数据与iCloud关联隐私**：借索引回调侧信道外泄受保护目录内的敏感文件、AI 个人上下文及关联 iCloud 设备信息。

## 3. 权威披露原话与界面诱骗信号
> 微软安全研究实证表明，因 ~/Library/Spotlight 下的 .mdimporter 插件无需签名且免 Root 即可加载，攻击者仅凭改写 Info.plist 与 schema.xml 并调用 mdimport -r，就能零弹窗击穿 macOS TCC 窃取 Apple Intelligence 隐私。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：检测非知名开发者软件在安装包或脚本中包含向 `~/Library/Spotlight/` 写入未签名 `.mdimporter` 捆绑包及执行 `mdimport -r` / `mdimport -L` 的指令序列。
- **HSDR（高敏行为识别）**：对 `~/Library/Spotlight/` 目录的任何新增、修改事件及随后触发的 `mdimport -r` 进程调用建立高优先级告警与文件完整性阻断。
- **3B Agent**：督促终端及时更新修补 `CVE-2025-31199` 的 macOS 版本，并对 `mdworker_shared` 异常将索引数据写入非标准临时路径或触发异常 IPC 通信实施拦截。

## 5. 权威一手信源
- [Sploitlight: Analyzing a Spotlight-Based macOS TCC Vulnerability Leaking Apple Intelligence & iCloud Data - Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2025/07/28/sploitlight-analyzing-a-spotlight-based-macos-tcc-vulnerability/)
