---
title: "[APT] 韩国网站登录强制安全插件安装页被篡改投递伪装网银安全控件TrollAgent"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-53B"
category: "[高危权限诱导] Permission Inducement"
is_apt: true
region: "韩国政企与行业协会用户"
date: "2024-02"
ui_self_check: "受害者在访问韩国行业协会网站登录前弹出的“必须安装安全程序（NX_PRNMAN/TrustPKI）”提示界面，按韩国网银与政务常规习惯点击下载并安装带有效签名的安全插件，导致同步植入TrollAgent后门与窃密器。"
tags:
  - "Hop-53B"
  - "APT"
  - "UI诱骗合标"
---

# [APT] 韩国网站登录强制安全插件安装页被篡改投递伪装网银安全控件TrollAgent

## 0. §四.4 界面诱骗一句话自检
> 受害者在访问韩国行业协会网站登录前弹出的“必须安装安全程序（NX_PRNMAN/TrustPKI）”提示界面，按韩国网银与政务常规习惯点击下载并安装带有效签名的安全插件，导致同步植入TrollAgent后门与窃密器。

## 1. 事件摘要与核心载体
AhnLab ASEC 披露朝鲜 Kimsuky 组织利用韩国网站登录前普遍强制安装键盘加密/PKI 安全控件的用户习惯实施精准投毒（感染超 3,000 例）：用户在登录界面看到“需先安装安全程序”提示点击下载 `NX_PRNMAN` 或 `TrustPKI` 安装包，程序携带盗用的韩国防务公司有效签名，前台完成安全控件安装同时植入 TrollAgent 远控与窃密器。

## 2. 端侧交互行为链（4 阶段）
1. 用户访问韩国特定协会或机构登录页，界面弹出“登录前须安装必备安全控件”提示框 → 2. 按日常网银/政务操作习惯点击下载安全控件安装器（仅在特定时间窗替换为带毒包） → 3. 运行带被盗防务企业有效数字签名的安装程序完成常规控件安装 → 4. 后台静默释放 Go 语言编写的 TrollAgent 后门与浏览器凭据窃密木马。

## 3. 权威披露原话与界面诱骗信号
> Upon accessing and attempting to log in to the organization's website, the website prompts the users to install security programs first... there have been over 3,000 cases of infection.

## 4. 3B Agent 端侧防御与检测要点
针对依赖本地安全插件的政务金融登录流，端侧校验插件安装包签名主体是否与控件原厂（如 RaonSecure/AhnLab/Initech）严格匹配，拦截跨主体异构签名安装包。

## 5. 权威一手信源
- [AhnLab ASEC: TrollAgent Infects Systems Upon Security Program Installation](https://asec.ahnlab.com/en/61934/)
