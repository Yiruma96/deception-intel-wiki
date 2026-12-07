---
title: "[事件] Android官方FileProvider目录过度暴露规范揭示配置root-path（与）致零权限恶意应用窃取私有数据库与覆写原生库"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-09"
hop: "Hop-140A"
ui_self_check: "当高权Android应用在FileProvider中错误配置<root-path>（对应根目录/）或宽泛<external-path>时，零权限恶意应用即可借跨应用URI访问其沙箱私有数据库或覆写原生库触发任意代码执行。"
---

# [事件] Android官方FileProvider目录过度暴露规范揭示配置root-path（与）致零权限恶意应用窃取私有数据库与覆写原生库

## 0. §四.4 界面诱骗一句话自检
> 当高权Android应用在FileProvider中错误配置<root-path>（对应根目录/）或宽泛<external-path>时，零权限恶意应用即可借跨应用URI访问其沙箱私有数据库或覆写原生库触发任意代码执行。

## 1. 事件摘要与核心载体
Android Developers官方安全风险规范《Improperly Exposed Directories to FileProvider》（归属OWASP MASVS-STORAGE）剖析了Android文件共享组件FileProvider配置过宽引发的沙箱击穿风险：若应用在XML路径配置中使用<root-path>（映射整机根目录/）或直接共享.与/等宽泛路径，等同于向外部暴露应用沙箱私有目录与/sdcard，攻击者可利用常规Content URI交互读取目标敏感数据库，甚至在授予写权限时直接覆写宿主原生SO库从而在宿主权限上下文中执行任意代码。

## 2. 端侧交互行为链（4 阶段）
1. 零敏感权限恶意应用落地Android终端，扫描本机高信任应用是否存在配置<root-path>或宽泛路径的FileProvider → 2. 通过常规系统分享或跨应用Content URI请求触发目标FileProvider路径解析 → 3. 绕过Android应用沙箱隔离，直接读取目标私有数据库中的账密与令牌，或借写权限覆写宿主原生动态库 → 4. 无需向用户弹出新权限请求即实现跨应用窃密或代码执行

## 3. 权威披露核心信号与界面诱骗机制
> Android官方FileProvider规范警示配置<root-path>会向外部暴露应用沙箱与根目录，可致攻击者窃取私有数据库或覆写原生库实现任意代码执行。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应在静态审计中自动标红FileProvider XML中包含<root-path>、path="."或将敏感文件置于<external-path>的高危配置，强制收窄至独立子目录并仅授予最小读权限。

## 5. 权威一手信源
- [Improperly Exposed Directories to FileProvider | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/file-providers)
