---
title: "[事件] CryCryptor假冒加拿大卫生部官方防疫接触追踪应用诱导授予存储权限加密全盘文件案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "加拿大"
date: "2020-06"
hop: "Hop-85B"
ui_self_check: "受害者在仿冒加拿大卫生部COVID-19接触追踪官网点击下载安装包，启动后点击允许访问设备照片媒体和文件权限弹窗即触发全盘文档加密。"
---

# [事件] CryCryptor假冒加拿大卫生部官方防疫接触追踪应用诱导授予存储权限加密全盘文件案

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒加拿大卫生部COVID-19接触追踪官网点击下载安装包，启动后点击允许访问设备照片媒体和文件权限弹窗即触发全盘文档加密。

## 1. 事件摘要与核心载体
在加拿大政府宣布推出官方防疫应用前夕，攻击者抢先搭建两个高仿Health Canada官方界面的钓鱼网站分发伪装防疫追踪工具CryCryptor；受害者下载安装并在首次启动点击同意系统文件读写权限请求后，木马立即遍历加密设备上所有常见格式文档，在每个受感染目录下投放含勒索邮箱的readme说明文件。

## 2. 端侧交互行为链（4 阶段）
1. 搭建像素级仿冒加拿大卫生部官方防疫接触者追踪门户诱骗公众点击下载安装包 → 2. 侧载安装伪装成COVID-19 Tracing官方图标的应用并首次点击启动 → 3. 首屏弹出系统文件与媒体访问运行时授权框诱导用户以开启防疫记录为由点击允许 → 4. 获权瞬间遍历外部存储加密各类文档图片并在各目录生成readme勒索联系说明

## 3. 权威披露原话与界面诱骗信号
> New ransomware CryCryptor has been targeting Android users in Canada, distributed via two websites under the guise of an official COVID-19 tracing app provided by Health Canada, encrypting the most common types of files on the device.

## 4. 3B Agent 端侧防御与检测要点
通过page-tagger识别仿冒公共卫生机构的侧载落地页，结合SG + HSDR对刚获取存储权限即高频覆写异构后缀文档的进程实施毫秒级挂起。

## 5. 权威一手信源
- [New ransomware posing as COVID-19 tracing app targets Canada; ESET offers decryptor](https://www.welivesecurity.com/2020/06/24/new-ransomware-uses-covid19-tracing-guise-target-canada-decryptor-eset/)
