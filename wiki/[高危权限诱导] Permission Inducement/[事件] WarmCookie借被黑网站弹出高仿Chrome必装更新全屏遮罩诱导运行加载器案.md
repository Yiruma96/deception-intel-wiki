---
title: "[事件] WarmCookie借被黑网站弹出高仿Chrome必装更新全屏遮罩诱导运行加载器案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "欧洲 / 全球"
date: "2024-06"
hop: "Hop-69B"
ui_self_check: "受害者在正常访问被篡改网站时，被覆盖全屏的高仿Google Chrome浏览器版本过旧必装更新提示遮罩页欺骗，点击立即更新按钮下载并双击运行伪装脚本从而植入后门。"
---

# [事件] WarmCookie借被黑网站弹出高仿Chrome必装更新全屏遮罩诱导运行加载器案

## 0. §四.4 界面诱骗一句话自检
> 受害者在正常访问被篡改网站时，被覆盖全屏的高仿Google Chrome浏览器版本过旧必装更新提示遮罩页欺骗，点击立即更新按钮下载并双击运行伪装脚本从而植入后门。

## 1. 事件摘要与核心载体
初始访问经纪人利用被植入恶意脚本的高权重正规网站，在访客浏览时弹出高仿Chrome浏览器紧急更新全屏遮罩窗，诱导点击更新按钮下载并手动双击运行伪装脚本，释放驻留WarmCookie（BadSpace）远控后门。

## 2. 端侧交互行为链（4 阶段）
1. 访问被注入恶意前端脚本的正规网站 → 2. 页面覆盖高仿Chrome浏览器必装更新遮罩层诱导点击更新 → 3. 下载更新压缩包并手动双击运行内置恶意脚本 → 4. 后台拉取并驻留WarmCookie后门采集主机信息投递后续载荷

## 3. 权威披露原话与界面诱骗信号
> Imagine visiting your favorite website with the same address that you always use and it tells you that your browser needs an update.

## 4. 3B Agent 端侧防御与检测要点
正规浏览器均通过内置菜单静默更新而非网页全屏弹窗下载脚本，端侧应限制脚本宿主直接双击运行来自下载目录的外部脚本文件。

## 5. 权威一手信源
- [Backdoor BadSpace delivered by high-ranking infected websites - G DATA](https://blog.gdatasoftware.com/2024/06/37947-badspace-backdoor)
- [Fake Update Campaign Delivering WarmCookie Malware - Broadcom](https://www.broadcom.com/support/security-center/protection-bulletin/fake-update-campaign-delivering-warmcookie-malware)
