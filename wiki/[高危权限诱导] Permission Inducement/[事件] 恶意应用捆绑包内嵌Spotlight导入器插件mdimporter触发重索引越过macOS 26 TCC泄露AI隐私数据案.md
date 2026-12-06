---
title: "[事件] 恶意应用捆绑包内嵌Spotlight导入器插件mdimporter触发重索引越过macOS 26 TCC泄露AI隐私数据案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2025-09"
hop: "Hop-98B"
ui_self_check: "用户在macOS 26（Tahoe）上打开一款看似普通的第三方应用后，系统全程未弹出任何完全磁盘访问或文件夹TCC请求框，但应用内部寄生的Spotlight插件已借系统索引服务代读越界泄露受TCC保护文件及Apple Intelligence本地数据。"
---

# [事件] 恶意应用捆绑包内嵌Spotlight导入器插件mdimporter触发重索引越过macOS 26 TCC泄露AI隐私数据案

## 0. §四.4 界面诱骗一句话自检
> 用户在macOS 26（Tahoe）上打开一款看似普通的第三方应用后，系统全程未弹出任何完全磁盘访问或文件夹TCC请求框，但应用内部寄生的Spotlight插件已借系统索引服务代读越界泄露受TCC保护文件及Apple Intelligence本地数据。

## 1. 事件摘要与核心载体
Objective-See创始人Patrick Wardle在《From Spotlight to Apple Intelligence》研究中披露直至macOS 26（Tahoe）依然有效的Spotlight插件TCC越界旁路机制：常规安全工具往往仅监控`/Library/Spotlight/`与`~/Library/Spotlight/`目录，但当用户被诱导下载并首次运行一个普通第三方`.app`捆绑包时，macOS Spotlight子系统会自动发现并注册寄生在该应用包内部`Contents/Library/Spotlight/*.mdimporter`的自定义元数据导入插件；攻击者针对macOS 26封堵`mdimport -i`的变化改用`mdimport -r`请求Spotlight服务端重新导入目标UTI文件，从而借具备高TCC读取特权的系统索引进程解析受保护隐私文档乃至供给Apple Intelligence的本地敏感索引数据并通过旁路外传，全程零TCC弹窗。

## 2. 端侧交互行为链（4 阶段）
1. 诱导用户下载运行外观正常的第三方macOS应用捆绑包，其内部`Contents/Library/Spotlight/`隐藏自定义`.mdimporter`插件 → 2. 绕过仅监控系统标准Spotlight插件目录的传统安全防线，由macOS自动挂载注册包内导入器插件 → 3. 在macOS 26（Tahoe）上调用`mdimport -r`强制触发Spotlight后台服务使用插件重新解析受TCC保护的特定类型文件 → 4. 借系统Spotlight子系统既有磁盘访问权限在插件侧读取受保护文件内容与Apple Intelligence关联隐私数据，零TCC弹窗完成侧信道窃密

## 3. 权威披露原话与界面诱骗信号
> Objective-See披露的实证研究表明，第三方应用只要将恶意.mdimporter插件直接寄生在自身App捆绑包的Contents/Library/Spotlight/目录下即可被系统自动注册，并在macOS 26上配合mdimport -r触发重索引，从而零弹窗越界泄露受TCC保护文件及Apple Intelligence底层数据。

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR在任何新下载`.app`首次挂载与运行前递归扫描`Contents/Library/Spotlight/`子目录，对未获知名开发者公证却内置自定义`.mdimporter`且运行时调用`mdimport -r`的应用立即挂起审查。

## 5. 权威一手信源
- [From Spotlight to Apple Intelligence: Malicious App-Bundled mdimporter Plugins Leaking TCC Data on macOS 26 - Objective-See](https://objective-see.org/blog/blog_0x81.html)
