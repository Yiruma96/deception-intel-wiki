---
title: "[APT] APT28组织XAgentOSX后门配合诱饵文档驻留Mac终端开启键盘监听并窃取本地iPhone全量备份案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "欧美政企与军工科研"
date: "2017-02"
hop: "Hop-95B"
ui_self_check: "防务或政企人员在Mac上双击伪装规划文档的投递包后，二阶段植入体XAgentOSX在后台静默运行键盘记录器、抓取桌面屏幕快照，并专门扫描导出连接过该Mac的iPhone本地全量备份数据。"
---

# [APT] APT28组织XAgentOSX后门配合诱饵文档驻留Mac终端开启键盘监听并窃取本地iPhone全量备份案

## 0. §四.4 界面诱骗一句话自检
> 防务或政企人员在Mac上双击伪装规划文档的投递包后，二阶段植入体XAgentOSX在后台静默运行键盘记录器、抓取桌面屏幕快照，并专门扫描导出连接过该Mac的iPhone本地全量备份数据。

## 1. 事件摘要与核心载体
Palo Alto Networks Unit 42与Bitdefender等披露APT28（Sofacy / Fancy Bear）针对macOS高价值目标部署的核心后门XAgentOSX（与前置PDF诱饵捆绑器Komplex共享同一开发者工程路径）：当前置诱饵利用逼真PDF文档稳住受害者完成驻留后，会进一步拉取功能完备的XAgentOSX模块；该模块不仅具备硬件探针、进程枚举、桌面屏幕截图与持续键盘敲击记录（Keylogger）能力，还专门针对高管习惯用Mac备份手机的特点检索提取iOS设备本地备份目录。

## 2. 端侧交互行为链（4 阶段）
1. 鱼叉邮件投递伪装航天或政务PDF文档的前置捆绑包诱导Mac目标双击打开展示真实诱饵PDF → 2. 后台静默写入伪装系统更新的LaunchAgent（com.apple.updates.plist）拉取二阶段核心后门XAgentOSX → 3. 启动全局键盘记录模块持续捕获密码输入并按C2指令截取当前Mac桌面屏幕图像 → 4. 深度遍历Mac本地移动设备同步目录打包盗取目标iPhone历史备份文件经RC4加密回传

## 3. 权威披露原话与界面诱骗信号
> Unit 42技术报告指出，与Komplex诱饵捆绑器同源开发的APT28主力macOS后门XAgentOSX被投放至受控Mac后，通过RC4加密HTTP通道执行远程Shell交互、持续键盘记录、屏幕抓图及敏感备份文件窃取。

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR阻断伪装文档Bundle写入`com.apple.updates.plist`假冒系统plist名称，并对非Finder/iTunes进程访问MobileSync手机备份目录与挂载全局按键钩子触发高危告警。

## 5. 权威一手信源
- [XAgentOSX: Sofacy's XAgent macOS Tool Delivered Following Komplex Lures - Unit 42](https://unit42.paloaltonetworks.com/unit42-xagentosx-sofacys-xagent-macos-tool/)
- [Sofacy's Komplex OS X PDF-Decoy Binder Analysis - Unit 42](https://unit42.paloaltonetworks.com/unit42-sofacys-komplex-os-x-trojan/)
