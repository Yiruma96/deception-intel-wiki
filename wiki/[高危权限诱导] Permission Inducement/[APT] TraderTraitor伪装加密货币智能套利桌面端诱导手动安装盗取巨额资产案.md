---
title: "[APT] TraderTraitor伪装加密货币智能套利桌面端诱导手动安装盗取巨额资产案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2022-04"
hop: "Hop-84A"
ui_self_check: "受害者在精美的量化交易软件安装界面及应用内账户注册窗口中，被高薪招聘试用智能套利组合工具的话术诱导，手动将签名应用拖入系统目录运行并输入邮箱密码完成激活授权。"
---

# [APT] TraderTraitor伪装加密货币智能套利桌面端诱导手动安装盗取巨额资产案

## 0. §四.4 界面诱骗一句话自检
> 受害者在精美的量化交易软件安装界面及应用内账户注册窗口中，被高薪招聘试用智能套利组合工具的话术诱导，手动将签名应用拖入系统目录运行并输入邮箱密码完成激活授权。

## 1. 事件摘要与核心载体
朝鲜国家级组织搭建精美官网分发伪装加密高频套利工具的桌面磁盘映像，借高薪招聘诱导从业者手动安装注册，趁检查更新时解密执行定制远控木马盗走巨额加密资产。

## 2. 端侧交互行为链（4 阶段）
1. 通过社交平台高薪职位诱饵引导区块链从业者访问精美量化套利软件官网 → 2. 诱导下载带开发者签名的跨平台桌面磁盘映像并手动安装注册账号 → 3. 应用借同步检查软件更新之名将用户注册信息回传并拉取加密载荷 → 4. 在子进程静默解密运行定制远控木马搜刮本地私钥并发起链上盗币交易

## 3. 权威披露原话与界面诱骗信号
> The malicious applications are derived from a variety of open-source projects and purport to be cryptocurrency trading or price prediction tools.

## 4. 3B Agent 端侧防御与检测要点
实施严格企业应用白名单管控，监控桌面框架应用借内置更新函数派生子进程执行临时目录载荷的行为。

## 5. 权威一手信源
- [TraderTraitor: North Korean State-Sponsored APT Targets Blockchain Companies (AA22-108A) - CISA](https://www.cisa.gov/news-events/cybersecurity-advisories/aa22-108a)
