---
title: "[事件] JokerSpy组件调用Spotlight元数据接口静默探测完全磁盘访问TCC授权状态并分阶段驻留窃密案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2023-06"
hop: "Hop-90A"
ui_self_check: "受害者运行伪装实用程序后，内置探测模块先在后台静默测试是否已获完全磁盘访问（Full Disk Access）与屏幕录制TCC权限，再按权限等级投放Python后门shared.dat与伪装IntelliJ目录组件。"
---

# [事件] JokerSpy组件调用Spotlight元数据接口静默探测完全磁盘访问TCC授权状态并分阶段驻留窃密案

## 0. §四.4 界面诱骗一句话自检
> 受害者运行伪装实用程序后，内置探测模块先在后台静默测试是否已获完全磁盘访问（Full Disk Access）与屏幕录制TCC权限，再按权限等级投放Python后门shared.dat与伪装IntelliJ目录组件。

## 1. 事件摘要与核心载体
Objective-See分析针对macOS与加密货币机构的模块化间谍后门JokerSpy：其专门包含一个名为xcc的权限侦察二进制文件，不直接冒然触发易引起警觉的读取报错，而是巧妙调用macOS Spotlight搜索API（MDQueryCreate / MDQueryExecute）查询系统/Library/Application Support/com.apple.TCC/TCC.db元数据以无感精准判断当前进程是否已获Full Disk Access与辅助功能、录屏权限，再分阶段下发Python远控窃密脚本。

## 2. 端侧交互行为链（4 阶段）
1. 捆绑伪装生产力或看盘工具诱导macOS用户运行初始加载程序 → 2. 启动xcc侦察组件调用Spotlight MDQuery接口静默探测本机TCC完全磁盘访问授权状态 → 3. 结合终端权限态势诱导补齐屏幕录制或辅助功能授权并在隐藏目录释放Python后门shared.dat → 4. 建立加密反向控制连接按需执行全盘敏感文档检索、桌面截屏与凭据导出

## 3. 权威披露原话与界面诱骗信号
> To check for Full Disk Access before deploying its Python backdoors such as shared.dat, JokerSpy's xcc binary makes use of Spotlight APIs MDQueryCreate and MDQueryExecute referencing /Library/Application Support/com.apple.TCC/TCC.db.

## 4. 3B Agent 端侧防御与检测要点
通过HSDR监控非搜索类未知进程调用MDQueryCreate针对com.apple.TCC数据库路径开展TCC授权探测及随后拉起隐藏Python脚本的行为。

## 5. 权威一手信源
- [The Mac Malware of 2023: JokerSpy Spotlight FDA Probing and Backdoor Analysis](https://objective-see.org/blog/blog_0x77.html)
