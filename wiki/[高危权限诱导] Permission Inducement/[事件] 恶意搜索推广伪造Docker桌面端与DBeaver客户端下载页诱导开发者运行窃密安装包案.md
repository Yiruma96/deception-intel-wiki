---
title: "[事件] 恶意搜索推广伪造Docker桌面端与DBeaver客户端下载页诱导开发者运行窃密安装包案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "美国与欧洲"
date: "2026-07"
hop: "Hop-79B"
ui_self_check: "软件开发人员在搜索开发工具时被高仿Docker桌面端或DBeaver数据库客户端下载页面诱导手动下载运行伪装安装包导致云凭证与浏览器密码被窃取。"
---

# [事件] 恶意搜索推广伪造Docker桌面端与DBeaver客户端下载页诱导开发者运行窃密安装包案

## 0. §四.4 界面诱骗一句话自检
> 软件开发人员在搜索开发工具时被高仿Docker桌面端或DBeaver数据库客户端下载页面诱导手动下载运行伪装安装包导致云凭证与浏览器密码被窃取。

## 1. 事件摘要与核心载体
攻击者针对开发者工具检索需求投放恶意广告并托管伪造的Docker桌面端与DBeaver数据库客户端下载落地页，诱导研发人员下载运行捆绑恶意加载器的安装程序，窃取本地云配置密钥、数据库凭据与钱包资产。

## 2. 端侧交互行为链（4 阶段）
1. 搜索推广与托管页面展示高仿容器桌面端或数据库客户端下载入口 → 2. 诱导开发者点击下载按钮获取捆绑恶意脚本或动态库的安装包 → 3. 开发者以高权限运行安装程序触发侧加载或内存解密加载器 → 4. 遍历窃取浏览器凭据、云环境配置文件及加密钱包数据外传

## 3. 权威披露原话与界面诱骗信号
> utilized Docker Hub to distribute a fake Docker Desktop install

## 4. 3B Agent 端侧防御与检测要点
强制研发终端通过受控软件源校验开发者工具哈希与发布者证书，实时阻断新装开发程序异常读取浏览器密码库及云端密钥目录的行为。

## 5. 权威一手信源
- [Cisco Talos - UAT-11795 deploys novel Starland RAT and bespoke WLDR C2 implant](https://blog.talosintelligence.com/uat-11795-deploys-novel-starland-rat-and-bespoke-wldr-c2-implant-in-financially-motivated-campaign/)
- [Huntress - Inside FakeAgent Malvertising Campaign](https://www.huntress.com/blog/fakeagent-claude-desktop-malvertising-ends-in-dotnet-rat)
