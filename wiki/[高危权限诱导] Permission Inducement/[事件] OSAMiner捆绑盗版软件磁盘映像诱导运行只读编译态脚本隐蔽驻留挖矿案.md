---
title: "[事件] OSAMiner捆绑盗版软件磁盘映像诱导运行只读编译态脚本隐蔽驻留挖矿案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "亚太与全球"
date: "2021-01"
hop: "Hop-84B"
ui_self_check: "受害者在挂载盗版办公软件或游戏破解磁盘映像后的访达窗口中，被必读破解激活安装说明诱导双击运行捆绑了只读编译态脚本的木马化激活程序并放行执行。"
---

# [事件] OSAMiner捆绑盗版软件磁盘映像诱导运行只读编译态脚本隐蔽驻留挖矿案

## 0. §四.4 界面诱骗一句话自检
> 受害者在挂载盗版办公软件或游戏破解磁盘映像后的访达窗口中，被必读破解激活安装说明诱导双击运行捆绑了只读编译态脚本的木马化激活程序并放行执行。

## 1. 事件摘要与核心载体
OSAMiner捆绑于盗版办公软件与游戏破解磁盘映像中，利用破解安装说明诱导用户运行嵌套只读编译态脚本规避检测，常驻后台挖矿并强杀活动监视器。

## 2. 端侧交互行为链（4 阶段）
1. 将恶意载荷打包进热门办公套件与大型游戏的盗版破解磁盘映像 → 2. 利用映像内必读破解说明诱导用户双击执行木马化安装包 → 3. 释放多层嵌套且伪装成配置文件与图片的只读编译态脚本 → 4. 注册用户启动代理常驻挖矿并轮询强杀系统活动监视器与安全工具

## 3. 权威披露原话与界面诱骗信号
> Although some IoCs were retrieved from the wild and from dynamic execution by researchers, the fact that the malware authors used run-only AppleScripts prevented much further analysis.

## 4. 3B Agent 端侧防御与检测要点
监控脚本解释器执行只读编译态载荷及伪装扩展名文件落盘行为，结合进程强杀异常识别隐蔽挖矿驻留。

## 5. 权威一手信源
- [FADE DEAD | Adventures in Reversing Malicious Run-Only AppleScripts - SentinelOne](https://www.sentinelone.com/labs/fade-dead-adventures-in-reversing-malicious-run-only-applescripts/)
