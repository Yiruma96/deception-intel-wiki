---
title: "[事件] NDSS 2023 CONQUER剖析借Android无障碍主动内容查询（Content Queries）绕过密码掩码与密码管理器自动填充窃密案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2023-02"
hop: "Hop-126A"
ui_self_check: "即便密码输入框采用星号掩码显示或用户使用密码管理器自动填充，恶意应用一旦获得Android无障碍权限，仍可通过主动高频发起内容查询（CONQUER）并在短时间窗内提取输入状态恢复受害者登录口令。"
---

# [事件] NDSS 2023 CONQUER剖析借Android无障碍主动内容查询（Content Queries）绕过密码掩码与密码管理器自动填充窃密案

## 0. §四.4 界面诱骗一句话自检
> 即便密码输入框采用星号掩码显示或用户使用密码管理器自动填充，恶意应用一旦获得Android无障碍权限，仍可通过主动高频发起内容查询（CONQUER）并在短时间窗内提取输入状态恢复受害者登录口令。

## 1. 事件摘要与核心载体
NDSS Symposium 2023发表口令窃取研究《Do Not Give A Dog Bread Every Time He Wags His Tail: Stealing Passwords through Content Queries (CONQUER) Attack》：在梳理Android无障碍服务滥用谱系基础上，重点揭示恶意无障碍服务无需依赖传统被动按键事件，仅凭向系统主动发起高频率内容查询（Content Queries）即可绕过常规掩码防护窃取用户口令；研究进一步评估了密码管理器自动填充场景——只要受害者在密码管理器填入密码后未在极短毫秒内立即按下登录键，恶意无障碍服务仍可通过主动内容查询高效截获不区分大小写的密码内容，结合传感器与语义模式进一步恢复原始凭据。

## 2. 端侧交互行为链（4 阶段）
1. 恶意应用借辅助工具名义诱导用户开启Android无障碍服务权限 → 2. 监测到用户进入银行、邮箱或社交应用登录界面（含启用密码管理器自动填充的场景） → 3. 绕过传统被动键盘监听，高频主动向无障碍框架发起Content Queries读取输入框瞬时状态 → 4. 在用户点击登录按钮前的短暂窗口内截获明文或准明文口令并结合语义特征还原完整密码

## 3. 权威披露核心信号与界面诱骗机制
> NDSS 2023 CONQUER实证恶意无障碍服务借主动高频内容查询甚至可在密码管理器自动填充后、点击登录前的短暂窗口内高效窃取用户口令。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应对持有无障碍权限的应用在密码输入框（TYPE_TEXT_VARIATION_PASSWORD）获得焦点期间高频调用getText/主动遍历节点树的行为实施强限流与屏蔽。

## 5. 权威一手信源
- [Do Not Give A Dog Bread Every Time He Wags His Tail: Stealing Passwords through Content Queries (CONQUER) Attack - NDSS 2023](https://www.ndss-symposium.org/wp-content/uploads/2023/02/ndss2023_f5_paper.pdf)
