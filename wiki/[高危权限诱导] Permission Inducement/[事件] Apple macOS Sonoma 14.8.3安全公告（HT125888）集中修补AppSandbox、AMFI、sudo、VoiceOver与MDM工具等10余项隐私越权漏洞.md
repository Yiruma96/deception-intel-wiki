---
title: "[事件] Apple macOS Sonoma 14.8.3安全公告（HT125888）集中修补AppSandbox、AMFI、sudo、VoiceOver与MDM工具等10余项隐私越权漏洞"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-12"
hop: "Hop-135B"
ui_self_check: "Apple在macOS Sonoma 14.8.3单次安全更新集中修补AppSandbox（CVE-2025-46289）、AMFI（CVE-2025-43519）、sudo（CVE-2025-43416）、VoiceOver（CVE-2025-43530）、MDM工具位置泄露（CVE-2025-43513）及Foundation拼写API越权读文件（CVE-2025-43518）。"
---

# [事件] Apple macOS Sonoma 14.8.3安全公告（HT125888）集中修补AppSandbox、AMFI、sudo、VoiceOver与MDM工具等10余项隐私越权漏洞

## 0. §四.4 界面诱骗一句话自检
> Apple在macOS Sonoma 14.8.3单次安全更新集中修补AppSandbox（CVE-2025-46289）、AMFI（CVE-2025-43519）、sudo（CVE-2025-43416）、VoiceOver（CVE-2025-43530）、MDM工具位置泄露（CVE-2025-43513）及Foundation拼写API越权读文件（CVE-2025-43518）。

## 1. 事件摘要与核心载体
Apple官方安全公告HT125888（macOS Sonoma 14.8.3，2025年12月发布）创纪录地在单次维护更新中集中封堵十余项覆盖沙箱、代码完整性、辅助功能与MDM组件的隐私越权与提权漏洞：包括AppSandbox文件处理逻辑缺陷（CVE-2025-46289）、AMFI访问控制（CVE-2025-43519）、sudo逻辑漏洞读取受保护用户数据（CVE-2025-43416）、VoiceOver（CVE-2025-43530）与Voice Control跨用户转写（CVE-2025-43516）、MDM Configuration Tools读取敏感位置（CVE-2025-43513）、Foundation拼写检查API越权读文件（CVE-2025-43518）、StorageKit路径解析（CVE-2025-43463）、Screen Time日志泄密（CVE-2025-43538）及FaceTime主叫伪装（CVE-2025-46287）。

## 2. 端侧交互行为链（4 阶段）
1. 低权限伪装工具落地未修补的macOS Sonoma终端，全程避免触发敏感TCC授权提示框 → 2. 借助AppSandbox逻辑漏洞（CVE-2025-46289）、Foundation拼写检查API（CVE-2025-43518）或VoiceOver/sudo缺陷（CVE-2025-43530/43416）跨边界读取受保护文件与隐私数据 → 3. 或利用FaceTime主叫伪装（CVE-2025-46287）配合MDM工具位置泄露实施精准社工欺诈 → 4. 完成零弹窗隐私窃密与提权

## 3. 权威披露核心信号与界面诱骗机制
> Apple HT125888在macOS Sonoma 14.8.3单次封堵AppSandbox、AMFI、sudo、VoiceOver、MDM配置工具与Foundation拼写API等十余项无弹窗隐私越权漏洞。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应核验Sonoma终端已升级至14.8.3及以上版本，HSDR需对普通进程滥用拼写检查API、VoiceOver辅助接口与sudo读取受保护隐私目录实施异常监控。

## 5. 权威一手信源
- [About the security content of macOS Sonoma 14.8.3 (HT125888) - Apple Support](https://support.apple.com/ja-jp/125888)
