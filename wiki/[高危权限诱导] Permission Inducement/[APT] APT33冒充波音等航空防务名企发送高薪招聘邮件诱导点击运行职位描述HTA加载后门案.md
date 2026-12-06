---
title: "[APT] APT33冒充波音等航空防务名企发送高薪招聘邮件诱导点击运行职位描述HTA加载后门案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "沙特阿拉伯 / 欧美防务航空业"
date: "2017-09"
hop: "Hop-70A"
ui_self_check: "航空与能源行业员工在收到仿冒波音或防务合资企业域名的招聘邮件后，被查看高薪航空岗位详情的话术诱导点击下载并允许运行职位描述HTA网页应用程序，在前台显示真实招聘链接的同时后台自动下载TURNEDUP后门。"
---

# [APT] APT33冒充波音等航空防务名企发送高薪招聘邮件诱导点击运行职位描述HTA加载后门案

## 0. §四.4 界面诱骗一句话自检
> 航空与能源行业员工在收到仿冒波音或防务合资企业域名的招聘邮件后，被查看高薪航空岗位详情的话术诱导点击下载并允许运行职位描述HTA网页应用程序，在前台显示真实招聘链接的同时后台自动下载TURNEDUP后门。

## 1. 事件摘要与核心载体
Mandiant披露伊朗背景APT33（Peach Sandstorm / Elfin）仿冒波音、诺格沙特航空合资公司等域名向航空与石化从业者发送招聘主题鱼叉邮件，诱导点击打开恶意HTML应用程序（.hta），界面呈现真实招聘网站职位信息，后台静默植入TURNEDUP等定制后门。

## 2. 端侧交互行为链（4 阶段）
1. 注册仿冒波音与沙特航空防务合资企业的相似域名发送高薪招聘邮件 → 2. 诱导航空与能源从业者点击链接下载并打开职位描述.hta文件 → 3. HTA窗口在前台正常渲染真实求职门户的岗位说明以麻痹受害者 → 4. 内嵌脚本在后台静默拉取并执行TURNEDUP与NETWIRE远控窃密后门

## 3. 权威披露原话与界面诱骗信号
> To the user, the file would appear as benign references to legitimate job postings; however, unbeknownst to the user, the .hta file also contained embedded code that automatically downloaded a custom APT33 backdoor.

## 4. 3B Agent 端侧防御与检测要点
在企业终端将.hta文件默认关联从mshta.exe剥离为记事本或直接通过端点策略拦截mshta执行来自邮件外链的外部脚本。

## 5. 权威一手信源
- [APT33 Targets Aerospace & Energy Sectors | Google Cloud Mandiant](https://cloud.google.com/blog/topics/threat-intelligence/apt33-insights-into-iranian-cyber-espionage)
- [What is APT33 (Peach Sandstorm / Elfin)? - Wiz](https://www.wiz.io/academy/threat-intel/what-is-apt33)
