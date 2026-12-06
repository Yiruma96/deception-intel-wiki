---
title: "[事件] Meta旗下Onavo虚拟专网借保护个人数据话术诱导开启常驻VpnService遭罚两千万澳元案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "澳大利亚与全球"
date: "2023-07"
hop: "Hop-85A"
ui_self_check: "受害者在应用详情与首屏界面被免费保护个人隐私安全的话术误导，点击批准系统VpnService连接请求开启全天候竞品遥测回传隧道。"
---

# [事件] Meta旗下Onavo虚拟专网借保护个人数据话术诱导开启常驻VpnService遭罚两千万澳元案

## 0. §四.4 界面诱骗一句话自检
> 受害者在应用详情与首屏界面被免费保护个人隐私安全的话术误导，点击批准系统VpnService连接请求开启全天候竞品遥测回传隧道。

## 1. 事件摘要与核心载体
Meta旗下Onavo Protect在应用商店以免费高速保护个人数据安全为核心诱导话术，诱导用户点击确认Android系统BIND_VPN_SERVICE连接请求建立后台常驻虚拟专网隧道，静默统计设备上所有竞品应用的启动频次、使用时长与访问记录供商业竞争分析，被澳大利亚联邦法院判罚2000万澳元。

## 2. 端侧交互行为链（4 阶段）
1. 商店详情页以免费高速保护个人信息安全话术吸引下载Onavo应用 → 2. 首屏隐藏商业情报采集用途并触发系统VpnService网络连接请求弹窗 → 3. 用户点击确定授予虚拟网卡全局流量接管与开机常驻权限 → 4. 常驻VPN隧道持续采集第三方应用活跃时长与网页访问记录回传母公司

## 3. 权威披露原话与界面诱骗信号
> Onavo Protect was promoted as a product that would keep users' data protected and safe, failing to adequately disclose that users' data would be used for purposes other than providing Onavo Protect, including Meta's commercial purposes.

## 4. 3B Agent 端侧防御与检测要点
依托SG + HSDR + page-tagger比对前端隐私保护承诺文案与VpnService常驻遥测采集行为的上下文意图偏差并向用户显式预警。

## 5. 权威一手信源
- [$20m penalty for Meta companies for conduct liable to mislead consumers about use of their data](https://www.accc.gov.au/media-release/20m-penalty-for-meta-companies-for-conduct-liable-to-mislead-consumers-about-use-of-their-data)
